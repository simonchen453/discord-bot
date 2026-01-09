#!/usr/bin/env python3
"""
Discord AI 机器人启动脚本（带详细日志）
"""
import asyncio
import signal
import sys
from config import get_settings
from core import AccountManager
from utils import setup_logger, get_logger

# 设置日志（同时输出到控制台和文件）
settings = get_settings()
setup_logger('discord_bot', settings.log_file, settings.log_level)
logger = get_logger(__name__)

# 同时输出到控制台
import logging
console = logging.StreamHandler()
console.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s [%(levelname)s] %(message)s', datefmt='%H:%M:%S')
console.setFormatter(formatter)
logging.getLogger().addHandler(console)


async def main():
    """主函数"""
    print("=" * 60)
    print("🤖 Discord AI 自动聊天机器人启动中...")
    print("=" * 60)
    
    # 加载配置
    try:
        print("📋 加载配置...")
        ai_config = settings.get_ai_config()
        print(f"✅ AI 提供商: {ai_config['provider']}")
        print(f"✅ 回复概率: {settings.reply_probability * 100}%")
        print(f"✅ 代理: {settings.proxy_url or '未配置'}")
    except Exception as e:
        print(f"❌ 配置加载失败: {e}")
        return
    
    # 创建账号管理器
    account_manager = AccountManager(settings)
    
    try:
        # 加载账号
        print("📝 加载账号配置...")
        account_manager.load_accounts()
        print(f"✅ 已加载 {len(account_manager.accounts)} 个账号")
        
        # 创建客户端
        print("🔧 创建客户端...")
        account_manager.create_clients()
        
        # 设置信号处理（优雅关闭）
        def signal_handler(sig, frame):
            print("\n⚠️  收到终止信号，正在优雅关闭...")
            asyncio.create_task(shutdown(account_manager))
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        # 启动所有客户端
        print("🚀 启动所有客户端...")
        print("-" * 60)
        await account_manager.start_all()
        
    except KeyboardInterrupt:
        print("\n⚠️  用户中断，正在关闭...")
        await shutdown(account_manager)
    except Exception as e:
        print(f"❌ 运行出错: {e}")
        import traceback
        traceback.print_exc()
        await shutdown(account_manager)
        sys.exit(1)


async def shutdown(account_manager: AccountManager):
    """优雅关闭"""
    print("🛑 正在关闭机器人...")
    await account_manager.stop_all()
    print("👋 机器人已完全关闭")
    sys.exit(0)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("👋 再见！")
