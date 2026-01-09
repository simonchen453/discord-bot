#!/usr/bin/env python3
"""
Discord Token 快速测试 - 验证 Token 能否登录
"""
import discord
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

async def test_login():
    token = os.getenv('ACCOUNT_1_TOKEN')
    
    if not token:
        print("❌ 未找到 ACCOUNT_1_TOKEN")
        return
    
    print(f"📡 正在测试 Token: {token[:20]}...{token[-10:]}")
    print("🔌 尝试登录 Discord...")
    
    client = discord.Client()
    
    @client.event
    async def on_ready():
        print(f"✅ 登录成功！")
        print(f"📛 用户名: {client.user.name}#{client.user.discriminator}")
        print(f"🆔 用户 ID: {client.user.id}")
        print(f"🌐 服务器数量: {len(client.guilds)}")
        print("\n🎉 Discord 连接测试成功！按 Ctrl+C 退出...")
        
        # 显示前 5 个服务器
        if client.guilds:
            print("\n📋 你加入的服务器:")
            for i, guild in enumerate(client.guilds[:5], 1):
                print(f"  {i}. {guild.name} (ID: {guild.id})")
    
    @client.event
    async def on_message(message):
        if message.author == client.user:
            return
        print(f"📨 收到消息: [{message.guild.name if message.guild else 'DM'}] {message.author.name}: {message.content[:50]}")
    
    try:
        await client.start(token)
    except discord.LoginFailure:
        print("❌ Token 无效或已过期")
    except Exception as e:
        print(f"❌ 连接失败: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(test_login())
    except KeyboardInterrupt:
        print("\n\n👋 测试结束")
