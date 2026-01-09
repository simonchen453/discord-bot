"""
代理配置工具
解析和管理 HTTP/SOCKS5 代理
"""
from typing import Optional, Dict
from urllib.parse import urlparse


def parse_proxy(proxy_url: Optional[str]) -> Optional[Dict[str, str]]:
    """
    解析代理 URL
    
    Args:
        proxy_url: 代理 URL，格式如 http://host:port 或 socks5://user:pass@host:port
    
    Returns:
        代理配置字典，适用于 httpx 和 aiohttp
    """
    if not proxy_url:
        return None
    
    parsed = urlparse(proxy_url)
    
    if parsed.scheme not in ['http', 'https', 'socks5', 'socks5h']:
        raise ValueError(f"不支持的代理协议: {parsed.scheme}。请使用 http、https 或 socks5")
    
    # 返回统一格式的代理配置
    return {
        "http://": proxy_url,
        "https://": proxy_url
    }


def get_proxy_for_discord() -> Optional[str]:
    """
    获取适用于 Discord 的代理配置
    discord.py-self 使用的格式
    """
    from config import get_settings
    
    settings = get_settings()
    return settings.proxy_url if settings.proxy_url else None
