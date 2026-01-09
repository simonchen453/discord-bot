# 如何获取 Discord Token - 完整教程

## ⚠️ 重要警告

> **Token 等同于你的密码！**
> 
> - ❌ 永远不要分享你的 Token
> - ❌ 不要将 Token 提交到 Git 仓库
> - ❌ 不要在公开场合展示 Token
> - ✅ Token 泄露后立即修改密码

---

## 📋 目录

1. [方法一：通过浏览器开发者工具（推荐）](#方法一通过浏览器开发者工具推荐)
2. [方法二：通过浏览器控制台](#方法二通过浏览器控制台)
3. [方法三：通过网络抓包工具](#方法三通过网络抓包工具)
4. [Token 验证](#token-验证)
5. [常见问题](#常见问题)

---

## 方法一：通过浏览器开发者工具（推荐）

这是最简单、最安全的方法。

### 步骤 1：打开 Discord 网页版

1. 打开浏览器（推荐 Chrome、Edge、Firefox）
2. 访问：https://discord.com/app
3. 登录你的 Discord 账号

### 步骤 2：打开开发者工具

**方式 A：快捷键**
- **Windows/Linux**: 按 `F12` 或 `Ctrl + Shift + I`
- **Mac**: 按 `Command + Option + I`

**方式 B：右键菜单**
1. 在页面空白处右键
2. 选择"检查"或"检查元素"（Inspect）

### 步骤 3：进入 Network（网络）标签

1. 在开发者工具顶部，点击 **Network** (网络) 标签
2. 如果看到很多请求，点击 🚫 清除按钮清空

### 步骤 4：触发网络请求

有两种方式：

**方式 A：刷新页面**
1. 按 `F5` 或 `Ctrl + R` (Mac: `Command + R`) 刷新页面
2. 会看到大量网络请求出现

**方式 B：发送消息**
1. 在任意频道发送一条消息（例如："test"）
2. 会产生新的网络请求

### 步骤 5：找到包含 Token 的请求

1. 在 Network 标签的搜索框（Filter）中输入：`api`
2. 找到任意一个发往 `discord.com/api/` 的请求
3. 点击该请求

### 步骤 6：复制 Token

1. 在右侧面板中，找到 **Headers** (请求头) 标签
2. 向下滚动，找到 **Request Headers** (请求标头)
3. 找到 `authorization` 字段
4. 复制该字段的值（这就是你的 Token！）

**Token 格式示例：**
YOUR_DISCORD_TOKEN_HERE

---

## 方法二：通过浏览器控制台

这个方法更快，但需要执行 JavaScript 代码。

### 步骤 1：打开控制台

1. 打开 Discord 网页版：https://discord.com/app
2. 按 `F12` 打开开发者工具
3. 点击 **Console** (控制台) 标签

### 步骤 2：执行代码

在控制台中粘贴以下代码并按回车：

```javascript
// 获取 Token
(webpackChunkdiscord_app.push([[''],{},e=>{m=[];for(let c in e.c)m.push(e.c[c])}]),m).find(m=>m?.exports?.default?.getToken!==void 0).exports.default.getToken()
```

**或者使用这个更简单的版本：**

```javascript
// 从 localStorage 获取 Token
window.localStorage.token.replace(/"/g, '')
```

### 步骤 3：复制输出

- 控制台会输出你的 Token
- 复制这个字符串

---

## 方法三：通过网络抓包工具

适合需要监控多个账号或批量获取的情况。

### 使用 Fiddler（Windows）

1. 下载并安装 [Fiddler](https://www.telerik.com/fiddler)
2. 打开 Fiddler，启用 HTTPS 解密
3. 打开 Discord 网页版或桌面客户端
4. 在 Fiddler 中查找发往 `discord.com/api/` 的请求
5. 查看请求头中的 `Authorization` 字段

### 使用 Charles（Mac/Windows）

1. 下载并安装 [Charles Proxy](https://www.charlesproxy.com/)
2. 配置 SSL 代理
3. 打开 Discord
4. 在 Charles 中查找 API 请求
5. 查看 `Authorization` 头

---

## Token 验证

获取 Token 后，验证是否有效：

### 方法 1：使用我们的机器人验证

1. 复制 `.env.example` 为 `.env`
2. 填入 Token：
   ```env
   ACCOUNT_1_TOKEN=你的Token
   ```
3. 运行测试：
   ```bash
   python3 -c "from config import get_settings; s = get_settings(); print('Token 有效!' if s.load_accounts() else 'Token 无效')"
   ```

### 方法 2：使用 Discord API 验证

在终端运行：

```bash
curl -H "Authorization: 你的Token" https://discord.com/api/v10/users/@me
```

如果返回你的用户信息（JSON 格式），说明 Token 有效。

### 方法 3：在线验证

**使用 Python 脚本：**

```python
import requests

token = "你的Token"
headers = {"Authorization": token}

response = requests.get("https://discord.com/api/v10/users/@me", headers=headers)

if response.status_code == 200:
    user = response.json()
    print(f"✅ Token 有效！")
    print(f"用户名: {user['username']}#{user['discriminator']}")
    print(f"用户 ID: {user['id']}")
else:
    print(f"❌ Token 无效！状态码: {response.status_code}")
```

---

## 🔐 Token 安全最佳实践

### 1. 保护你的 Token

```bash
# ✅ 正确做法
# 将 Token 存储在 .env 文件中
ACCOUNT_1_TOKEN=你的Token

# .env 文件已在 .gitignore 中，不会被提交
```

```python
# ❌ 错误做法
# 永远不要在代码中硬编码 Token
token = "MTE3NDc4ODQzMjE2NTQ1Nzky.GxYz-w.abc..."  # ❌ 危险！
```

### 2. Token 泄露后的处理

如果你的 Token 不慎泄露：

1. **立即修改密码**
   - 前往 Discord 设置 → 我的账户 → 修改密码
   - 修改密码后，所有 Token 都会失效

2. **启用两步验证（2FA）**
   - 设置 → 我的账户 → 启用两步验证
   - 增加账号安全性

3. **检查活跃会话**
   - 设置 → 授权的应用
   - 取消不认识的授权

### 3. 定期更换 Token

建议每个月更换一次密码，使旧 Token 失效。

---

## 📱 移动设备获取 Token

### Android 设备

1. 下载 **Aliucord**（Discord 修改版，支持插件）
2. 安装 "Token 插件"
3. 在插件设置中查看 Token

**或使用抓包：**
1. 安装 **HTTP Canary** 或 **Packet Capture**
2. 配置证书
3. 打开 Discord 应用
4. 在抓包工具中查找 `authorization` 头

### iOS 设备

1. 安装 **Stream** 抓包工具
2. 配置 HTTPS 解密
3. 打开 Discord 应用
4. 在 Stream 中查找 API 请求

---

## 🤔 常见问题

### Q1: Token 的格式是什么？

**用户 Token 格式：**
```
[用户ID的Base64].[时间戳].[HMAC签名]

YOUR_DISCORD_TOKEN_HERE
```

**特征：**
- 以 `M` 或 `N` 开头（用户 Token）
- 包含两个点（`.`）分隔三部分
- 总长度约 59-72 个字符

### Q2: Token 会过期吗？

**不会自动过期**，除非：
- ❌ 修改了密码
- ❌ 启用/禁用了两步验证
- ❌ Discord 检测到异常活动强制退出
- ❌ 手动退出所有设备

### Q3: 找不到 Authorization 字段？

**可能的原因：**
1. **没有刷新页面或发送消息**
   - 解决：刷新页面或在频道发送一条消息

2. **过滤器设置问题**
   - 解决：清除 Network 标签的所有过滤器

3. **使用了隐身模式或清除了 Cookies**
   - 解决：重新登录

### Q4: Token 是否区分大小写？

✅ **是的！** Token 严格区分大小写，必须完整复制。

### Q5: 可以同时使用多个 Token 吗？

✅ **可以！** 我们的机器人支持多账号：

```env
ACCOUNT_1_TOKEN=第一个账号的Token
ACCOUNT_2_TOKEN=第二个账号的Token
ACCOUNT_3_TOKEN=第三个账号的Token
```

### Q6: Bot Token 和 User Token 有什么区别？

| 特性 | User Token | Bot Token |
|------|-----------|-----------|
| 前缀 | M/N 开头 | 无固定前缀 |
| 获取方式 | 从浏览器获取 | 从开发者门户创建 |
| 权限 | 用户权限 | 机器人权限 |
| 使用限制 | ⚠️ 违反 ToS | ✅ 官方支持 |

**我们的机器人使用 User Token（selfbot），违反 Discord ToS！**

### Q7: Token 无效怎么办？

检查清单：
- [ ] Token 是否完整复制（包括所有字符）
- [ ] 是否包含引号或空格（去掉）
- [ ] 账号是否被封禁
- [ ] 密码是否被修改

---

## 🛠️ 实用工具

### Token 测试脚本

保存为 `test_token.py`：

```python
#!/usr/bin/env python3
"""Discord Token 测试工具"""
import requests
import sys

def test_token(token):
    """测试 Token 是否有效"""
    headers = {"Authorization": token}
    
    try:
        response = requests.get(
            "https://discord.com/api/v10/users/@me",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            user = response.json()
            print("✅ Token 有效！")
            print(f"📛 用户名: {user['username']}#{user['discriminator']}")
            print(f"🆔 用户 ID: {user['id']}")
            print(f"📧 邮箱: {user.get('email', '未验证')}")
            print(f"📱 手机: {'已绑定' if user.get('phone') else '未绑定'}")
            return True
        elif response.status_code == 401:
            print("❌ Token 无效！请检查是否正确复制。")
            return False
        else:
            print(f"⚠️  未知错误！状态码: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 请求失败: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1:
        token = sys.argv[1]
    else:
        token = input("请输入 Discord Token: ").strip()
    
    test_token(token)
```

使用方法：
```bash
python3 test_token.py "你的Token"
```

### 批量测试多个 Token

```python
#!/usr/bin/env python3
"""批量测试 Token"""
import requests

tokens = [
    "Token1",
    "Token2",
    "Token3",
]

for i, token in enumerate(tokens, 1):
    print(f"\n{'='*50}")
    print(f"测试账号 {i}:")
    print(f"{'='*50}")
    
    headers = {"Authorization": token}
    response = requests.get(
        "https://discord.com/api/v10/users/@me",
        headers=headers
    )
    
    if response.status_code == 200:
        user = response.json()
        print(f"✅ 有效 - {user['username']}#{user['discriminator']}")
    else:
        print(f"❌ 无效 - 状态码: {response.status_code}")
```

---

## 📚 相关文档

- [Discord 官方 API 文档](https://discord.com/developers/docs/intro)
- [项目 README](../README.md)
- [配置说明](.env.example)

---

## ⚖️ 法律声明

使用 User Token 进行自动化操作违反 Discord 服务条款。本教程仅供学习和研究使用。使用者需自行承担所有风险，包括但不限于账号被封禁。

**Discord 服务条款相关条款：**
> "You may not use self-bots or user-bots to access Discord."

---

**创建时间**: 2026-01-09  
**最后更新**: 2026-01-09  
**作者**: Discord AI Bot Project
