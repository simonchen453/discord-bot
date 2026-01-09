"""
Discord UI 交互功能
处理按钮、反应等交互
"""
import discord
from typing import List
from utils import get_logger

logger = get_logger(__name__)


class InteractionHandler:
    """交互处理器"""
    
    def __init__(self, client: discord.Client):
        """
        初始化交互处理器
        
        Args:
            client: Discord 客户端
        """
        self.client = client
    
    async def add_reaction(self, message: discord.Message, emoji: str) -> bool:
        """
        给消息添加反应
        
        Args:
            message: 消息对象
            emoji: emoji 字符串
        
        Returns:
            是否成功
        """
        try:
            await message.add_reaction(emoji)
            logger.debug(f"✅ 已添加反应: {emoji}")
            return True
        except Exception as e:
            logger.error(f"❌ 添加反应失败: {e}")
            return False
    
    async def remove_reaction(self, message: discord.Message, emoji: str) -> bool:
        """
        移除消息反应
        
        Args:
            message: 消息对象
            emoji: emoji 字符串
        
        Returns:
            是否成功
        """
        try:
            await message.remove_reaction(emoji, self.client.user)
            logger.debug(f"✅ 已移除反应: {emoji}")
            return True
        except Exception as e:
            logger.error(f"❌ 移除反应失败: {e}")
            return False
    
    async def click_button(self, message: discord.Message, custom_id: str) -> bool:
        """
        点击按钮
        
        Args:
            message: 包含按钮的消息
            custom_id: 按钮的 custom_id
        
        Returns:
            是否成功
        """
        try:
            # 注意：discord.py-self 可能需要特殊处理按钮点击
            # 这里提供基本框架，具体实现可能需要调整
            logger.info(f"尝试点击按钮: {custom_id}")
            # TODO: 实现按钮点击逻辑
            return True
        except Exception as e:
            logger.error(f"❌ 点击按钮失败: {e}")
            return False
