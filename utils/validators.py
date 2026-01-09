"""
输入验证工具
"""
import re


def validate_discord_token(token: str) -> bool:
    """
    验证 Discord token 格式
    
    Discord token 格式：
    - 用户 token: 以 M 或 N 开头的 base64 编码字符串
    - 格式通常为: YOUR_DISCORD_TOKEN_HERE
    
    Args:
        token: Discord token
    
    Returns:
        是否有效
    """
    if not token:
        return False
    
    # 基本格式检查
    pattern = r'^[MN][A-Za-z\d]{23}\.[A-Za-z\d_-]{6}\.[A-Za-z\d_-]{27}$'
    return bool(re.match(pattern, token))


def validate_snowflake(snowflake: str) -> bool:
    """
    验证 Discord Snowflake ID（服务器 ID、频道 ID 等）
    
    Args:
        snowflake: Discord ID
    
    Returns:
        是否有效
    """
    if not snowflake:
        return False
    
    try:
        # Snowflake 是 64 位整数
        id_int = int(snowflake)
        # Discord Snowflake 通常大于 100000000000000000
        return id_int > 100000000000000000
    except ValueError:
        return False
