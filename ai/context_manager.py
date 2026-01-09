"""
对话上下文管理
维护每个频道的聊天历史
"""
from typing import Dict, List
from collections import defaultdict
import time


class ContextManager:
    """对话上下文管理器"""
    
    def __init__(self, max_messages: int = 10):
        """
        初始化上下文管理器
        
        Args:
            max_messages: 每个频道保留的最大消息数
        """
        self.max_messages = max_messages
        # 使用字典存储每个频道的消息历史
        # 键为频道 ID，值为消息列表
        self._contexts: Dict[int, List[Dict]] = defaultdict(list)
        # 记录每个频道的最后活跃时间
        self._last_active: Dict[int, float] = {}
    
    def add_message(self, channel_id: int, role: str, content: str):
        """
        添加消息到上下文
        
        Args:
            channel_id: 频道 ID
            role: 角色（user 或 assistant）
            content: 消息内容
        """
        message = {
            "role": role,
            "content": content
        }
        
        self._contexts[channel_id].append(message)
        self._last_active[channel_id] = time.time()
        
        # 限制消息数量
        if len(self._contexts[channel_id]) > self.max_messages:
            # 删除最旧的消息（但保留至少一条）
            self._contexts[channel_id] = self._contexts[channel_id][-self.max_messages:]
    
    def get_context(self, channel_id: int) -> List[Dict[str, str]]:
        """
        获取频道的上下文消息
        
        Args:
            channel_id: 频道 ID
        
        Returns:
            消息历史列表
        """
        return self._contexts.get(channel_id, []).copy()
    
    def clear_context(self, channel_id: int):
        """
        清除频道的上下文
        
        Args:
            channel_id: 频道 ID
        """
        if channel_id in self._contexts:
            del self._contexts[channel_id]
        if channel_id in self._last_active:
            del self._last_active[channel_id]
    
    def cleanup_old_contexts(self, max_age_seconds: int = 3600):
        """
        清理长时间未活跃的上下文
        
        Args:
            max_age_seconds: 最大保留时间（秒），默认 1 小时
        """
        current_time = time.time()
        channels_to_remove = []
        
        for channel_id, last_active in self._last_active.items():
            if current_time - last_active > max_age_seconds:
                channels_to_remove.append(channel_id)
        
        for channel_id in channels_to_remove:
            self.clear_context(channel_id)
