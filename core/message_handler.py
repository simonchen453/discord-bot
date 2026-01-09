"""
消息处理器
过滤和路由消息到 AI 模块
"""
import discord
import random
import time
from typing import Set, Dict
from utils import get_logger

logger = get_logger(__name__)


class MessageHandler:
    """消息处理器"""
    
    def __init__(
        self,
        target_guild_ids: Set[int],
        target_channel_ids: Set[int],
        reply_probability: float,
        min_reply_interval: int
    ):
        """
        初始化消息处理器
        
        Args:
            target_guild_ids: 目标服务器 ID 集合（空表示所有）
            target_channel_ids: 目标频道 ID 集合（空表示所有）
            reply_probability: 回复概率 (0.0-1.0)
            min_reply_interval: 最小回复间隔（秒）
        """
        self.target_guild_ids = target_guild_ids
        self.target_channel_ids = target_channel_ids
        self.reply_probability = reply_probability
        self.min_reply_interval = min_reply_interval
        
        # 记录每个频道的最后回复时间
        self._last_reply_time: Dict[int, float] = {}
    
    def should_process_message(self, message: discord.Message, client_user_id: int) -> bool:
        """
        判断是否应该处理这条消息
        
        Args:
            message: Discord 消息对象
            client_user_id: 当前客户端用户 ID
        
        Returns:
            是否应该处理
        """
        # 1. 忽略自己的消息
        if message.author.id == client_user_id:
            return False
        
        # 2. 忽略机器人消息
        if message.author.bot:
            return False
        
        # 3. 检查是否在目标服务器（如果指定了）
        if self.target_guild_ids and message.guild:
            if message.guild.id not in self.target_guild_ids:
                return False
        
        # 4. 检查是否在目标频道（如果指定了）
        if self.target_channel_ids:
            if message.channel.id not in self.target_channel_ids:
                return False
        
        # 5. 检查回复间隔
        channel_id = message.channel.id
        current_time = time.time()
        last_reply = self._last_reply_time.get(channel_id, 0)
        
        if current_time - last_reply < self.min_reply_interval:
            logger.debug(
                f"频道 {channel_id} 距离上次回复时间太短，跳过回复"
            )
            return False
        
        # 6. 概率判断
        if random.random() > self.reply_probability:
            logger.debug(
                f"概率判断：不回复消息（概率: {self.reply_probability}）"
            )
            return False
        
        return True
    
    def mark_replied(self, channel_id: int):
        """
        标记已在某频道回复
        
        Args:
            channel_id: 频道 ID
        """
        self._last_reply_time[channel_id] = time.time()
    
    def get_message_info(self, message: discord.Message) -> str:
        """
        获取消息信息（用于日志）
        
        Args:
            message: Discord 消息对象
        
        Returns:
            格式化的消息信息
        """
        guild_name = message.guild.name if message.guild else "私聊"
        channel_name = message.channel.name if hasattr(message.channel, 'name') else str(message.channel.id)
        author_name = f"{message.author.name}#{message.author.discriminator}"
        
        return f"[{guild_name} #{channel_name}] {author_name}: {message.content[:50]}..."
