"""
账号管理操作
提供账号相关的管理功能
"""
import discord
from typing import Optional
from utils import get_logger

logger = get_logger(__name__)


class AccountOperations:
    """账号管理操作"""
    
    def __init__(self, client: discord.Client):
        """
        初始化账号操作
        
        Args:
            client: Discord 客户端
        """
        self.client = client
    
    async def join_guild(self, invite_code: str) -> bool:
        """
        加入服务器
        
        Args:
            invite_code: 邀请码
        
        Returns:
            是否成功
        """
        try:
            invite = await self.client.fetch_invite(invite_code)
            await invite.accept()
            logger.info(f"✅ 成功加入服务器: {invite.guild.name}")
            return True
        except Exception as e:
            logger.error(f"❌ 加入服务器失败: {e}")
            return False
    
    async def leave_guild(self, guild_id: int) -> bool:
        """
        退出服务器
        
        Args:
            guild_id: 服务器 ID
        
        Returns:
            是否成功
        """
        try:
            guild = self.client.get_guild(guild_id)
            if not guild:
                logger.warning(f"未找到服务器 ID: {guild_id}")
                return False
            
            await guild.leave()
            logger.info(f"✅ 已退出服务器: {guild.name}")
            return True
        except Exception as e:
            logger.error(f"❌ 退出服务器失败: {e}")
            return False
    
    async def change_nickname(self, guild_id: int, nickname: str) -> bool:
        """
        修改服务器昵称
        
        Args:
            guild_id: 服务器 ID
            nickname: 新昵称
        
        Returns:
            是否成功
        """
        try:
            guild = self.client.get_guild(guild_id)
            if not guild:
                logger.warning(f"未找到服务器 ID: {guild_id}")
                return False
            
            await guild.me.edit(nick=nickname)
            logger.info(f"✅ 已修改昵称为: {nickname}")
            return True
        except Exception as e:
            logger.error(f"❌ 修改昵称失败: {e}")
            return False
    
    async def change_username(self, username: str) -> bool:
        """
        修改用户名
        
        Args:
            username: 新用户名
        
        Returns:
            是否成功
        """
        try:
            await self.client.user.edit(username=username)
            logger.info(f"✅ 已修改用户名为: {username}")
            return True
        except Exception as e:
            logger.error(f"❌ 修改用户名失败: {e}")
            return False
    
    async def change_avatar(self, image_path: str) -> bool:
        """
        更换头像
        
        Args:
            image_path: 图片文件路径
        
        Returns:
            是否成功
        """
        try:
            with open(image_path, 'rb') as f:
                image_data = f.read()
            
            await self.client.user.edit(avatar=image_data)
            logger.info(f"✅ 已更换头像")
            return True
        except Exception as e:
            logger.error(f"❌ 更换头像失败: {e}")
            return False
    
    def validate_token(self) -> bool:
        """
        验证 Token 是否有效
        
        Returns:
            是否有效（通过检查是否已登录）
        """
        return self.client.user is not None
    
    def get_guild_list(self) -> list:
        """
        获取当前账号加入的所有服务器
        
        Returns:
            服务器信息列表
        """
        guilds = []
        for guild in self.client.guilds:
            guilds.append({
                'id': guild.id,
                'name': guild.name,
                'member_count': guild.member_count
            })
        return guilds
