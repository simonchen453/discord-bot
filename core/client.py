"""
Discord Selfbot 客户端封装
"""
import discord
from typing import Optional
from utils import get_logger, validate_discord_token

logger = get_logger(__name__)


class DiscordSelfbot(discord.Client):
    """Discord Selfbot 客户端"""
    
    def __init__(
        self,
        token: str,
        account_id: int,
        proxy: Optional[str] = None,
        **kwargs
    ):
        """
        初始化 Discord 客户端
        
        Args:
            token: Discord 用户 token
            account_id: 账号 ID（用于日志标识）
            proxy: 代理 URL
            **kwargs: 传递给 discord.Client 的其他参数
        """
        # 验证 token
        if not validate_discord_token(token):
            logger.warning(f"账号 {account_id} 的 token 格式可能不正确")
        
        self.token = token
        self.account_id = account_id
        self.proxy = proxy
        
        # 初始化 Discord 客户端 (discord.py-self 1.9.2)
        super().__init__(proxy=proxy, **kwargs)
        
        logger.info(f"账号 {account_id} 客户端已初始化")
    
    async def on_ready(self):
        """客户端就绪事件"""
        msg = f"✅ 账号 {self.account_id} 已登录: {self.user.name}#{self.user.discriminator} (ID: {self.user.id})"
        logger.info(msg)
        print(msg)
        print(f"📊 加入的服务器数量: {len(self.guilds)}")
        if self.guilds:
            print("📋 服务器列表:")
            for guild in self.guilds[:5]:
                print(f"   - {guild.name} (ID: {guild.id})")
        print("🎧 开始监听消息...")
        print("-" * 60)
    
    async def on_message(self, message):
        """收到消息事件 - 显示所有收到的消息"""
        if message.author == self.user:
            return
        
        guild_name = message.guild.name if message.guild else "私聊"
        author = f"{message.author.name}"
        content = message.content[:80] + "..." if len(message.content) > 80 else message.content
        
        print(f"📨 [{guild_name}] {author}: {content}")
    
    async def on_error(self, event_method: str, *args, **kwargs):
        """错误处理"""
        msg = f"❌ 账号 {self.account_id} 在 {event_method} 事件中发生错误"
        logger.error(msg, exc_info=True)
        print(msg)
    
    async def on_disconnect(self):
        """断开连接事件"""
        msg = f"⚠️  账号 {self.account_id} 已断开连接"
        logger.warning(msg)
        print(msg)
    
    async def on_resumed(self):
        """恢复连接事件"""
        msg = f"🔄 账号 {self.account_id} 已恢复连接"
        logger.info(msg)
        print(msg)
    
    async def start_bot(self):
        """启动机器人"""
        try:
            logger.info(f"正在启动账号 {self.account_id}...")
            await self.start(self.token)
        except discord.LoginFailure:
            logger.error(f"❌ 账号 {self.account_id} 登录失败：Token 无效")
            raise
        except Exception as e:
            logger.error(f"❌ 账号 {self.account_id} 启动失败: {e}")
            raise
    
    async def stop_bot(self):
        """停止机器人"""
        logger.info(f"正在停止账号 {self.account_id}...")
        await self.close()
        logger.info(f"账号 {self.account_id} 已停止")
