"""
仿人类行为模拟
"""
import random
import asyncio
from typing import Optional
from utils import get_logger

logger = get_logger(__name__)


class BehaviorSimulator:
    """仿人类行为模拟器"""
    
    def __init__(
        self,
        min_typing_delay: float,
        max_typing_delay: float,
        min_send_delay: float,
        max_send_delay: float
    ):
        """
        初始化行为模拟器
        
        Args:
            min_typing_delay: 最小打字延迟（秒）
            max_typing_delay: 最大打字延迟（秒）
            min_send_delay: 最小发送延迟（秒）
            max_send_delay: 最大发送延迟（秒）
        """
        self.min_typing_delay = min_typing_delay
        self.max_typing_delay = max_typing_delay
        self.min_send_delay = min_send_delay
        self.max_send_delay = max_send_delay
    
    def calculate_typing_time(self, message_length: int) -> float:
        """
        根据消息长度计算打字时间
        
        Args:
            message_length: 消息长度
        
        Returns:
            打字所需时间（秒）
        """
        # 基础延迟
        base_delay = random.uniform(self.min_typing_delay, self.max_typing_delay)
        
        # 根据长度增加延迟（每 10 个字符增加 0.1-0.3 秒）
        length_factor = (message_length // 10) * random.uniform(0.1, 0.3)
        
        total_delay = base_delay + length_factor
        
        # 限制最大延迟（避免等待太久）
        max_total_delay = self.max_typing_delay * 3
        return min(total_delay, max_total_delay)
    
    async def simulate_typing(self, channel, message_length: int):
        """
        模拟打字行为
        
        Args:
            channel: Discord 频道对象
            message_length: 即将发送的消息长度
        """
        typing_time = self.calculate_typing_time(message_length)
        logger.debug(f"模拟打字中... 预计 {typing_time:.2f} 秒")
        
        try:
            async with channel.typing():
                await asyncio.sleep(typing_time)
        except Exception as e:
            logger.warning(f"模拟打字失败: {e}")
            # 即使失败也等待一下
            await asyncio.sleep(random.uniform(self.min_typing_delay, self.max_typing_delay))
    
    async def random_send_delay(self):
        """发送前的随机延迟"""
        delay = random.uniform(self.min_send_delay, self.max_send_delay)
        logger.debug(f"发送前随机延迟: {delay:.2f} 秒")
        await asyncio.sleep(delay)
    
    def should_add_casual_touch(self, probability: float = 0.1) -> bool:
        """
        是否添加口语化元素（如 emoji、语气词）
        
        Args:
            probability: 添加概率
        
        Returns:
            是否添加
        """
        return random.random() < probability
    
    def get_random_emoji(self) -> Optional[str]:
        """获取随机 emoji"""
        emojis = ['😊', '👍', '😄', '🤔', '😅', '👌', '😂', '🎉', '✨', '💪']
        return random.choice(emojis) if random.random() < 0.3 else None
