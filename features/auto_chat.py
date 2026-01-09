"""
自动聊天功能
整合消息处理、AI 生成和行为模拟
"""
import discord
from config import Settings
from core.message_handler import MessageHandler
from ai import DeepseekProvider, OpenAIProvider, ContextManager
from .behavior import BehaviorSimulator
from utils import get_logger

logger = get_logger(__name__)


class AutoChatFeature:
    """自动聊天功能"""
    
    def __init__(self, client: discord.Client, settings: Settings):
        """
        初始化自动聊天功能
        
        Args:
            client: Discord 客户端
            settings: 配置对象
        """
        self.client = client
        self.settings = settings
        
        # 初始化消息处理器
        self.message_handler = MessageHandler(
            target_guild_ids=set(settings.get_guild_ids()),
            target_channel_ids=set(settings.get_channel_ids()),
            reply_probability=settings.reply_probability,
            min_reply_interval=settings.min_reply_interval
        )
        
        # 初始化 AI 提供商
        ai_config = settings.get_ai_config()
        if ai_config['provider'] == 'deepseek':
            self.ai_provider = DeepseekProvider(
                api_key=ai_config['api_key'],
                base_url=ai_config['base_url'],
                model=ai_config['model'],
                proxy=settings.proxy_url
            )
        else:  # openai
            self.ai_provider = OpenAIProvider(
                api_key=ai_config['api_key'],
                base_url=ai_config['base_url'],
                model=ai_config['model'],
                proxy=settings.proxy_url
            )
        
        # 初始化上下文管理器
        self.context_manager = ContextManager(
            max_messages=settings.context_message_count
        )
        
        # 初始化行为模拟器
        self.behavior_simulator = BehaviorSimulator(
            min_typing_delay=settings.min_typing_delay,
            max_typing_delay=settings.max_typing_delay,
            min_send_delay=settings.min_send_delay,
            max_send_delay=settings.max_send_delay
        )
        
        # 注册事件处理器
        self.client.event(self.on_message)
        
        logger.info(f"自动聊天功能已初始化（AI: {ai_config['provider']}）")
    
    async def on_message(self, message: discord.Message):
        """
        消息事件处理器
        
        Args:
            message: Discord 消息对象
        """
        # 检查是否应该处理这条消息
        if not self.message_handler.should_process_message(message, self.client.user.id):
            return
        
        # 记录消息信息
        msg_info = self.message_handler.get_message_info(message)
        logger.info(f"📨 收到消息: {msg_info}")
        print(f"🤖 准备回复: {msg_info}")
        
        try:
            # 1. 添加用户消息到上下文
            self.context_manager.add_message(
                channel_id=message.channel.id,
                role="user",
                content=message.content
            )
            
            # 2. 模拟打字延迟
            # 先预估回复长度（假设与用户消息长度相近）
            estimated_length = len(message.content)
            await self.behavior_simulator.simulate_typing(message.channel, estimated_length)
            
            # 3. 生成 AI 回复
            context = self.context_manager.get_context(message.channel.id)
            ai_response = await self.ai_provider.generate_response(
                messages=context,
                system_prompt=self.settings.ai_system_prompt
            )
            
            # 4. 可选：添加随机 emoji
            emoji = self.behavior_simulator.get_random_emoji()
            if emoji:
                ai_response = f"{ai_response} {emoji}"
            
            # 5. 发送前随机延迟
            await self.behavior_simulator.random_send_delay()
            
            # 6. 发送回复
            await message.channel.send(ai_response)
            
            # 7. 添加 AI 回复到上下文
            self.context_manager.add_message(
                channel_id=message.channel.id,
                role="assistant",
                content=ai_response
            )
            
            # 8. 标记已回复
            self.message_handler.mark_replied(message.channel.id)
            
            logger.info(f"✅ 已回复: {ai_response[:100]}...")
            print(f"💬 已发送回复: {ai_response[:100]}...")
            
        except Exception as e:
            logger.error(f"处理消息时发生错误: {e}", exc_info=True)
            print(f"❌ 回复失败: {e}")
    
    async def cleanup(self):
        """清理资源"""
        await self.ai_provider.close()
        logger.info("自动聊天功能已清理")
