"""
AI 提供商抽象基类
定义所有 AI 集成必须实现的接口
"""
from abc import ABC, abstractmethod
from typing import List, Dict


class AIProvider(ABC):
    """AI 提供商抽象基类"""
    
    @abstractmethod
    async def generate_response(
        self,
        messages: List[Dict[str, str]],
        system_prompt: str = None
    ) -> str:
        """
        生成 AI 回复
        
        Args:
            messages: 消息历史，格式为 [{"role": "user", "content": "..."}]
            system_prompt: 系统提示词
        
        Returns:
            AI 生成的回复文本
        """
        pass
    
    @abstractmethod
    async def close(self):
        """关闭 AI 客户端，释放资源"""
        pass
