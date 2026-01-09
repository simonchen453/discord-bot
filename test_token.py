#!/usr/bin/env python3
"""
Discord Token 测试工具
用于验证 Token 是否有效
"""
import sys
import requests
from typing import Optional


def test_token(token: str) -> bool:
    """
    测试 Discord Token 是否有效
    
    Args:
        token: Discord Token
    
    Returns:
        是否有效
    """
    print("🔍 正在测试 Token...")
    print(f"Token 预览: {token[:20]}...{token[-10:]}\n")
    
    headers = {"Authorization": token}
    
    try:
        response = requests.get(
            "https://discord.com/api/v10/users/@me",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            user = response.json()
            print("✅ Token 有效！\n")
            print("=" * 50)
            print("📊 账号信息:")
            print("=" * 50)
            print(f"📛 用户名: {user['username']}#{user['discriminator']}")
            print(f"🆔 用户 ID: {user['id']}")
            print(f"📧 邮箱: {user.get('email', '未验证')}")
            print(f"📱 手机: {'已绑定' if user.get('phone') else '未绑定'}")
            print(f"✔️  邮箱验证: {'是' if user.get('verified') else '否'}")
            print(f"🎨 头像: {user.get('avatar', '默认头像')}")
            
            # 显示 Nitro 信息
            premium_type = user.get('premium_type', 0)
            nitro_status = {
                0: "无",
                1: "Nitro Classic",
                2: "Nitro",
                3: "Nitro Basic"
            }
            print(f"💎 Nitro: {nitro_status.get(premium_type, '未知')}")
            
            # 显示账号创建时间
            user_id = int(user['id'])
            timestamp = ((user_id >> 22) + 1420070400000) / 1000
            from datetime import datetime
            created_at = datetime.fromtimestamp(timestamp)
            print(f"📅 账号创建: {created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            
            print("=" * 50)
            return True
            
        elif response.status_code == 401:
            print("❌ Token 无效！")
            print("\n可能的原因：")
            print("- Token 复制不完整")
            print("- Token 已过期（密码被修改）")
            print("- Token 格式错误")
            print("\n请重新获取 Token")
            return False
            
        elif response.status_code == 403:
            print("❌ Token 被禁用！")
            print("\n你的账号可能：")
            print("- 被封禁或锁定")
            print("- 需要验证邮箱/手机")
            print("- 触发了 Discord 的安全检测")
            return False
            
        else:
            print(f"⚠️  未知错误！")
            print(f"HTTP 状态码: {response.status_code}")
            print(f"响应内容: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ 请求超时！")
        print("请检查网络连接")
        return False
        
    except requests.exceptions.ConnectionError:
        print("❌ 连接失败！")
        print("请检查：")
        print("- 网络连接是否正常")
        print("- 是否需要配置代理")
        print("- Discord API 是否可访问")
        return False
        
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        return False


def validate_token_format(token: str) -> bool:
    """
    验证 Token 格式
    
    Args:
        token: Token 字符串
    
    Returns:
        格式是否正确
    """
    # 去除首尾空格和引号
    token = token.strip().strip('"').strip("'")
    
    # 基本长度检查
    if len(token) < 50:
        print("❌ Token 格式错误：长度太短")
        print(f"当前长度: {len(token)}，预期: 59-72 个字符")
        return False
    
    # 检查是否包含两个点
    if token.count('.') != 2:
        print("❌ Token 格式错误：应包含两个点（.）分隔三个部分")
        return False
    
    # 检查开头
    if not (token.startswith('M') or token.startswith('N')):
        print("⚠️  警告：用户 Token 通常以 M 或 N 开头")
        print("你可能复制了 Bot Token，请检查")
    
    return True


def main():
    """主函数"""
    print("=" * 50)
    print("Discord Token 测试工具")
    print("=" * 50)
    print()
    
    # 从命令行参数或输入获取 Token
    if len(sys.argv) > 1:
        token = sys.argv[1]
    else:
        print("请输入 Discord Token：")
        token = input().strip()
    
    # 去除可能的引号和空格
    token = token.strip().strip('"').strip("'")
    
    if not token:
        print("❌ 未输入 Token！")
        sys.exit(1)
    
    # 验证格式
    print("\n🔍 验证 Token 格式...")
    if not validate_token_format(token):
        print("\n❓ 是否继续测试？(y/n)")
        choice = input().strip().lower()
        if choice != 'y':
            print("已取消")
            sys.exit(1)
    else:
        print("✅ Token 格式验证通过")
    
    print()
    
    # 测试 Token
    is_valid = test_token(token)
    
    # 退出码
    sys.exit(0 if is_valid else 1)


if __name__ == "__main__":
    main()
