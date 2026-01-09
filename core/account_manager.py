"""
多账号管理器
管理多个 Discord 客户端实例
"""
import asyncio
from typing import List, Dict
from config import AccountConfig, Settings
from .client import DiscordSelfbot
from utils import get_logger

logger = get_logger(__name__)


class AccountManager:
    """多账号管理器"""
    
    def __init__(self, settings: Settings):
        """
        初始化账号管理器
        
        Args:
            settings: 配置对象
        """
        self.settings = settings
        self.accounts: List[AccountConfig] = []
        self.clients: Dict[int, DiscordSelfbot] = {}
        self._tasks: List[asyncio.Task] = []
    
    def load_accounts(self):
        """从配置加载账号"""
        self.accounts = self.settings.load_accounts()
        logger.info(f"已加载 {len(self.accounts)} 个账号配置")
    
    def create_clients(self):
        """为每个账号创建客户端"""
        from features.auto_chat import AutoChatFeature
        
        for account in self.accounts:
            client = DiscordSelfbot(
                token=account.token,
                account_id=account.account_id,
                proxy=self.settings.proxy_url
            )
            
            # 添加自动聊天功能
            auto_chat = AutoChatFeature(client, self.settings)
            
            self.clients[account.account_id] = client
            logger.info(f"账号 {account.account_id} 客户端已创建")
    
    async def start_all(self):
        """启动所有客户端"""
        logger.info(f"正在启动 {len(self.clients)} 个客户端...")
        
        for account_id, client in self.clients.items():
            task = asyncio.create_task(
                client.start_bot(),
                name=f"client-{account_id}"
            )
            self._tasks.append(task)
        
        logger.info("所有客户端已启动")
        
        # 等待所有任务完成（或出错）
        try:
            await asyncio.gather(*self._tasks)
        except Exception as e:
            logger.error(f"客户端运行出错: {e}")
            await self.stop_all()
            raise
    
    async def stop_all(self):
        """停止所有客户端"""
        logger.info("正在停止所有客户端...")
        
        # 取消所有任务
        for task in self._tasks:
            if not task.done():
                task.cancel()
        
        # 关闭所有客户端
        close_tasks = [
            client.stop_bot()
            for client in self.clients.values()
        ]
        
        if close_tasks:
            await asyncio.gather(*close_tasks, return_exceptions=True)
        
        logger.info("所有客户端已停止")
    
    def get_client(self, account_id: int) -> DiscordSelfbot:
        """
        获取指定账号的客户端
        
        Args:
            account_id: 账号 ID
        
        Returns:
            客户端实例
        """
        return self.clients.get(account_id)
