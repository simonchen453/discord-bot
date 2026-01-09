"""
配置管理模块
使用 Pydantic 加载和验证环境变量配置
"""
from typing import Optional, List
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
import os


class AccountConfig:
    """单个账号配置"""
    def __init__(self, token: str, account_id: int):
        self.token = token
        self.account_id = account_id


class Settings(BaseSettings):
    """应用程序配置"""
    
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        case_sensitive=False,
        extra='ignore'
    )
    
    # AI 配置
    ai_provider: str = Field(default="deepseek", description="AI 提供商：openai 或 deepseek")
    
    # Deepseek 配置
    deepseek_api_key: Optional[str] = Field(default=None, description="Deepseek API 密钥")
    deepseek_base_url: str = Field(default="https://api.deepseek.com", description="Deepseek API 地址")
    deepseek_model: str = Field(default="deepseek-chat", description="Deepseek 模型名称")
    
    # OpenAI 配置
    openai_api_key: Optional[str] = Field(default=None, description="OpenAI API 密钥")
    openai_base_url: str = Field(default="https://api.openai.com/v1", description="OpenAI API 地址")
    openai_model: str = Field(default="gpt-3.5-turbo", description="OpenAI 模型名称")
    
    # Discord 目标配置
    target_guild_ids: Optional[str] = Field(default=None, description="目标服务器 ID，逗号分隔")
    target_channel_ids: Optional[str] = Field(default=None, description="目标频道 ID，逗号分隔")
    
    # 行为配置
    reply_probability: float = Field(default=0.3, ge=0.0, le=1.0, description="回复概率")
    min_typing_delay: float = Field(default=1.0, ge=0.0, description="最小打字延迟（秒）")
    max_typing_delay: float = Field(default=3.0, ge=0.0, description="最大打字延迟（秒）")
    min_send_delay: float = Field(default=0.5, ge=0.0, description="发送前最小延迟（秒）")
    max_send_delay: float = Field(default=2.0, ge=0.0, description="发送前最大延迟（秒）")
    min_reply_interval: int = Field(default=30, ge=0, description="最小回复间隔（秒）")
    
    # AI 对话配置
    context_message_count: int = Field(default=10, ge=1, description="上下文消息数量")
    ai_system_prompt: str = Field(
        default="你是一个友好的 Discord 用户，用自然、轻松的语气聊天。回复要简短、口语化，偶尔使用 emoji。不要透露你是 AI。",
        description="AI 系统提示词"
    )
    
    # 代理配置
    proxy_url: Optional[str] = Field(default=None, description="代理 URL")
    
    # 日志配置
    log_level: str = Field(default="INFO", description="日志级别")
    log_file: str = Field(default="logs/discord_bot.log", description="日志文件路径")
    
    @field_validator('max_typing_delay')
    @classmethod
    def validate_typing_delay(cls, v, info):
        """验证最大打字延迟必须大于最小打字延迟"""
        min_delay = info.data.get('min_typing_delay', 0)
        if v < min_delay:
            raise ValueError(f"最大打字延迟（{v}）必须大于等于最小打字延迟（{min_delay}）")
        return v
    
    @field_validator('max_send_delay')
    @classmethod
    def validate_send_delay(cls, v, info):
        """验证最大发送延迟必须大于最小发送延迟"""
        min_delay = info.data.get('min_send_delay', 0)
        if v < min_delay:
            raise ValueError(f"最大发送延迟（{v}）必须大于等于最小发送延迟（{min_delay}）")
        return v
    
    def get_guild_ids(self) -> List[int]:
        """获取目标服务器 ID 列表"""
        if not self.target_guild_ids:
            return []
        return [int(gid.strip()) for gid in self.target_guild_ids.split(',') if gid.strip()]
    
    def get_channel_ids(self) -> List[int]:
        """获取目标频道 ID 列表"""
        if not self.target_channel_ids:
            return []
        return [int(cid.strip()) for cid in self.target_channel_ids.split(',') if cid.strip()]
    
    def load_accounts(self) -> List[AccountConfig]:
        """从环境变量加载所有账号配置"""
        # 确保环境变量已加载
        from dotenv import load_dotenv
        load_dotenv()
        
        accounts = []
        account_num = 1
        
        while True:
            token_key = f"ACCOUNT_{account_num}_TOKEN"
            token = os.getenv(token_key)
            
            if not token:
                break
            
            accounts.append(AccountConfig(token=token, account_id=account_num))
            account_num += 1
        
        if not accounts:
            raise ValueError("未找到任何账号配置！请在 .env 文件中配置至少一个 ACCOUNT_N_TOKEN")
        
        return accounts
    
    def get_ai_config(self) -> dict:
        """获取 AI 配置"""
        if self.ai_provider.lower() == "deepseek":
            if not self.deepseek_api_key:
                raise ValueError("使用 Deepseek 时必须配置 DEEPSEEK_API_KEY")
            return {
                "provider": "deepseek",
                "api_key": self.deepseek_api_key,
                "base_url": self.deepseek_base_url,
                "model": self.deepseek_model
            }
        elif self.ai_provider.lower() == "openai":
            if not self.openai_api_key:
                raise ValueError("使用 OpenAI 时必须配置 OPENAI_API_KEY")
            return {
                "provider": "openai",
                "api_key": self.openai_api_key,
                "base_url": self.openai_base_url,
                "model": self.openai_model
            }
        else:
            raise ValueError(f"不支持的 AI 提供商: {self.ai_provider}。请使用 'openai' 或 'deepseek'")


# 全局配置实例
settings: Optional[Settings] = None


def get_settings() -> Settings:
    """获取配置实例（单例模式）"""
    global settings
    if settings is None:
        settings = Settings()
    return settings
