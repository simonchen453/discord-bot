"""
Deepseek API 集成
"""
from typing import List, Dict
import aiohttp
from .base import AIProvider
from utils import get_logger

logger = get_logger(__name__)


class DeepseekProvider(AIProvider):
    """Deepseek AI 提供商"""
    
    def __init__(self, api_key: str, base_url: str, model: str, proxy: str = None):
        """
        初始化 Deepseek 提供商
        
        Args:
            api_key: API 密钥
            base_url: API 基础 URL
            model: 模型名称
            proxy: 代理 URL（可选）
        """
        self.api_key = api_key
        self.base_url = base_url.rstrip('/')
        self.model = model
        self.proxy = proxy
        self._session = None
    
    async def _get_session(self) -> aiohttp.ClientSession:
        """获取或创建 HTTP 会话"""
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession(
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                }
            )
        return self._session
    
    async def generate_response(
        self,
        messages: List[Dict[str, str]],
        system_prompt: str = None
    ) -> str:
        """
        生成 AI 回复
        
        Args:
            messages: 消息历史
            system_prompt: 系统提示词
        
        Returns:
            AI 生成的回复
        """
        try:
            session = await self._get_session()
            
            # 构建请求消息
            request_messages = []
            if system_prompt:
                request_messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            request_messages.extend(messages)
            
            # 调用 API
            url = f"{self.base_url}/chat/completions"
            payload = {
                "model": self.model,
                "messages": request_messages,
                "temperature": 0.8,  # 稍高的温度使回复更自然
                "max_tokens": 500,   # 限制回复长度
                "stream": False
            }
            
            logger.debug(f"调用 Deepseek API: {url}")
            
            async with session.post(url, json=payload, proxy=self.proxy) as response:
                response.raise_for_status()
                data = await response.json()
                
                # 提取回复内容
                content = data['choices'][0]['message']['content']
                logger.info(f"Deepseek 生成回复成功，长度: {len(content)}")
                return content.strip()
                
        except aiohttp.ClientError as e:
            logger.error(f"Deepseek API 请求失败: {e}")
            raise
        except KeyError as e:
            logger.error(f"Deepseek API 响应格式错误: {e}")
            raise
        except Exception as e:
            logger.error(f"Deepseek 生成回复时发生未知错误: {e}")
            raise
    
    async def close(self):
        """关闭会话"""
        if self._session and not self._session.closed:
            await self._session.close()
            logger.debug("Deepseek 会话已关闭")
