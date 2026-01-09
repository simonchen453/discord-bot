# Discord AI 自动聊天机器人

> ⚠️ **警告**: 使用 selfbot（自动化用户账号）违反 Discord 服务条款，可能导致账号被永久封禁。本项目仅供学习和研究使用，使用风险自负！

## 🚀 快速命令参考

| 操作 | macOS/Linux | Windows |
|------|------------|---------|
| 安装依赖 | `pip3 install -r requirements.txt` | `pip install -r requirements.txt` |
| 运行机器人 | `python3 main.py` | `python main.py` |
| 测试 Token | `python3 test_token.py "你的Token"` | `python test_token.py "你的Token"` |

一个功能完善的 Discord AI 自动聊天机器人，支持多账号管理、智能对话、仿人类行为模拟，可有效提升账号活跃度。

## ✨ 核心功能

### 🤖 AI 智能对话
- 支持 **Deepseek**（推荐，成本低）和 **OpenAI/ChatGPT**
- 上下文感知，对话更自然
- 可自定义 AI 角色和风格

### 👥 多账号管理
- 支持同时运行多个 Discord 账号
- 基于环境变量的安全配置
- 独立的行为模拟和风控

### 🎭 仿人类行为
- **随机打字延迟**：根据消息长度模拟真实打字速度
- **智能回复概率**：不是每条消息都回复，更自然
- **随机 Emoji**：偶尔添加表情符号
- **回复间隔控制**：避免频繁刷屏

### 🛡️ 风控系统
- 基于概率的回复决策
- 频道级别的回复间隔限制
- 支持代理（HTTP/SOCKS5）
- 完整的日志记录和监控

### 🔧 账号管理
- 自动加入/退出服务器
- 修改用户名、昵称
- 更换头像
- Token 有效性验证

## 📋 系统要求

- **Python**: 3.11.6 或更高版本
- **操作系统**: Windows、macOS、Linux
- **网络**: 建议配置代理（国内环境）

> 💡 **注意**: macOS 和 Linux 系统请使用 `python3` 和 `pip3` 命令
> 
> 📖 **详细说明**: [系统兼容性说明](docs/系统兼容性说明.md)

## 🚀 快速开始

### 1. 安装依赖

```bash
# 克隆项目（或直接进入项目目录）
cd discord-bot

# 安装 Python 依赖
# macOS/Linux 使用：
pip3 install -r requirements.txt

# Windows 使用：
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
# 复制配置模板
cp .env.example .env

# 编辑 .env 文件
nano .env  # 或使用你喜欢的编辑器
```

**必须配置的项目**：

```env
# Discord 账号 Token（必填）
ACCOUNT_1_TOKEN=你的Discord_Token

# AI 提供商选择
AI_PROVIDER=deepseek  # 或 openai

# Deepseek API（推荐）
DEEPSEEK_API_KEY=你的Deepseek_API密钥

# 或 OpenAI API
# OPENAI_API_KEY=你的OpenAI_API密钥
```

### 3. 运行机器人

```bash
# macOS/Linux:
python3 main.py

# Windows:
python main.py
```

成功启动后，你会看到类似输出：

```
============================================================
🤖 Discord AI 自动聊天机器人启动中...
============================================================
📋 加载配置...
✅ AI 提供商: deepseek
✅ 回复概率: 30.0%
✅ 代理: 未配置
📝 加载账号配置...
已加载 1 个账号配置
🔧 创建客户端...
账号 1 客户端已创建
🚀 启动所有客户端...
✅ 账号 1 已登录: YourUsername#1234 (ID: 123456789)
```

## 📖 配置说明

### 获取 Discord Token

> 📘 **完整教程**: [如何获取 Discord Token - 详细图文教程](docs/获取Discord_Token教程.md)

**快速步骤**：

1. **打开 Discord 网页版**
   - 访问：https://discord.com/app
   - 登录你的账号

2. **打开开发者工具**
   - 按 `F12` (Windows/Linux) 或 `Command + Option + I` (Mac)

3. **进入 Network 标签**
   - 点击顶部的 **Network** (网络) 标签
   - 点击清除按钮 🚫 清空现有请求

4. **触发网络请求**
   - 按 `F5` 刷新页面，或
   - 在任意频道发送一条消息

5. **查找 Token**
   - 在搜索框输入 `api`
   - 点击任意一个 `discord.com/api/` 请求
   - 在右侧 **Headers** → **Request Headers** 中
   - 找到 `authorization` 字段的值
   - 这就是你的 Token！

**Token 格式示例**：
YOUR_DISCORD_TOKEN_HERE

> ⚠️ **安全提示**: 
> - Token 等同于你的密码，永远不要分享！
> - 不要将 Token 提交到 Git 仓库（已在 .gitignore 中配置）
> - 如果 Token 泄露，立即修改密码

### 多账号配置

在 `.env` 文件中添加多个账号：

```env
ACCOUNT_1_TOKEN=第一个账号的Token
ACCOUNT_2_TOKEN=第二个账号的Token
ACCOUNT_3_TOKEN=第三个账号的Token
# 以此类推...
```

### 目标服务器/频道配置

```env
# 只在特定服务器回复（留空表示所有服务器）
TARGET_GUILD_IDS=123456789,987654321

# 只在特定频道回复（留空表示所有频道）
TARGET_CHANNEL_IDS=111111111,222222222
```

### 行为参数调整

```env
# 回复概率（0.0-1.0），0.3 表示 30% 概率回复
REPLY_PROBABILITY=0.3

# 打字延迟范围（秒）
MIN_TYPING_DELAY=1.0
MAX_TYPING_DELAY=3.0

# 发送延迟范围（秒）
MIN_SEND_DELAY=0.5
MAX_SEND_DELAY=2.0

# 最小回复间隔（秒），避免频繁回复同一频道
MIN_REPLY_INTERVAL=30
```

### AI 角色自定义 🎭

> 💡 **重要**：优化 AI Prompt 可以让机器人更智能、更贴合你的社区！

**默认配置**（通用版）：
```env
AI_SYSTEM_PROMPT=你是一个活跃的社区成员。核心要求：1.认真理解对话上下文 2.基于具体内容回复 3.避免Nice Cool空话 4.回复简短1-2句...
```

**针对不同社区优化**：

| 社区类型 | 推荐配置 | 详细文档 |
|---------|---------|----------|
| 🪙 Web3/加密货币 | 资深 Web3 从业者，熟悉 DeFi/NFT | [Web3 配置指南](docs/Web3_Prompt配置.md) |
| 🎮 游戏社区 | 热爱游戏的玩家，分享技巧 | [AI Prompt 优化](docs/AI_Prompt优化指南.md) |
| 💻 技术开发者 | 经验丰富的开发者，解决问题 | [AI Prompt 优化](docs/AI_Prompt优化指南.md) |
| 📱 通用社区 | 友好的社区成员 | 使用默认配置 |

📖 **完整优化指南**: [AI Prompt 优化指南](docs/AI_Prompt优化指南.md)

**快速示例（Web3 版）**：
```env
CONTEXT_MESSAGE_COUNT=15
AI_SYSTEM_PROMPT=你是一个资深的Web3从业者...熟悉Web3术语(DYOR WAGMI GM NGMI等)...
```

## 📚 文档索引

| 文档 | 说明 |
|------|------|
| [获取 Discord Token 教程](docs/获取Discord_Token教程.md) | 详细的 Token 获取步骤（3种方法） |
| [AI Prompt 优化指南](docs/AI_Prompt优化指南.md) | 5种场景的 AI 优化配置 |
| [Web3 Prompt 配置](docs/Web3_Prompt配置.md) | Web3/加密货币社区专用配置 |
| [安全性评估](docs/安全性评估.md) | discord.py-self 安全性分析 |
| [系统兼容性说明](docs/系统兼容性说明.md) | macOS/Linux/Windows 命令差异 |

---

## 🔐 安全提示

### ⛔ 风险警告

1. **账号封禁风险**: 使用 selfbot 违反 Discord ToS，可能导致账号被永久封禁
2. **不要用于重要账号**: 建议只在测试账号上使用
3. **频率控制**: 不要设置过高的回复概率或过于频繁的回复

### 🛡️ 安全最佳实践

1. **保护 Token**: 
   - 永远不要将 `.env` 文件提交到 Git
   - 不要在公开场合分享 Token
   - 定期更换密码

2. **使用代理** (推荐):
   ```env
   PROXY_URL=http://127.0.0.1:7890
   # 或 SOCKS5
   PROXY_URL=socks5://127.0.0.1:1080
   ```

3. **适度使用**:
   - 回复概率建议 0.2-0.4
   - 回复间隔建议 30 秒以上
   - 不要 24/7 运行

## 📊 日志查看

日志文件位于 `logs/discord_bot.log`，实时查看：

```bash
tail -f logs/discord_bot.log
```

日志级别设置（在 `.env` 中）：

```env
LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR
```

## ❓ 常见问题 FAQ

### 1. 为什么有 "Could not fetch client build number" 警告？

**这是正常现象！** discord.py-self 无法获取某些元数据，不影响功能。可以安全忽略。

详见：[安全性评估 - 常见警告](docs/安全性评估.md)

### 2. AI 回复太通用，像机器人怎么办？

**优化 AI Prompt！** 默认配置可能不适合你的社区。

解决方法：
- Web3 社区 → 使用 [Web3 专业版配置](docs/Web3_Prompt配置.md)
- 其他社区 → 查看 [AI Prompt 优化指南](docs/AI_Prompt优化指南.md)

### 3. macOS/Linux 上运行报错 "command not found: python"

使用 `python3` 而不是 `python`：
```bash
python3 main.py
pip3 install -r requirements.txt
```

详见：[系统兼容性说明](docs/系统兼容性说明.md)

### 4. discord.py-self 安全吗？

**代码安全，但有封号风险。** 使用 selfbot 违反 Discord ToS。

建议：
- ✅ 仅在测试账号使用
- ✅ 降低回复频率（20-30%）
- ✅ 使用代理
- ❌ 不在重要账号使用

详见：[安全性评估完整报告](docs/安全性评估.md)

### 5. 如何查看机器人是否在工作？

机器人运行后会显示：
```
✅ 账号 1 已登录: YourName#0
📊 加入的服务器数量: 5
🎧 开始监听消息...
📨 [服务器名] 用户: 消息内容
```

如果收到消息决定回复，会显示：
```
🤖 准备回复: ...
💬 已发送回复: ...
```

---

## 🛠️ 故障排除

### Token 无效

```
❌ 账号 1 登录失败：Token 无效
```

**解决方法**: 
1. 检查 Token 是否完整复制
2. 尝试重新获取 Token
3. 确认账号是否被封禁

### API 连接失败

```
❌ Deepseek API 请求失败
```

**解决方法**:
1. 检查 API Key 是否正确
2. 确认网络连接
3. 尝试配置代理

### 无法安装依赖

```bash
# macOS/Linux 使用国内镜像源
pip3 install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# Windows 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 🎯 使用技巧

### 降低封号风险

1. **调整回复频率**
   ```env
   REPLY_PROBABILITY=0.2  # 20% 概率（更保守）
   MIN_REPLY_INTERVAL=60  # 至少 60 秒才回复
   ```

2. **使用代理**
   ```env
   PROXY_URL=socks5://127.0.0.1:1080
   ```

3. **限制运行时间**
   - 不要 24/7 运行
   - 每天运行 4-6 小时即可

### 提升回复质量

1. **增加上下文**
   ```env
   CONTEXT_MESSAGE_COUNT=15  # 理解更多历史对话
   ```

2. **优化 System Prompt**
   - 根据社区类型选择合适的 prompt
   - 查看 [AI Prompt 优化指南](docs/AI_Prompt优化指南.md)

3. **调整行为参数**
   ```env
   MIN_TYPING_DELAY=2.0  # 打字更慢，更像真人
   MAX_TYPING_DELAY=5.0
   ```

---

## 📚 项目结构

```
discord-bot/
├── config/          # 配置管理
├── core/            # Discord 核心功能
├── ai/              # AI 集成
├── features/        # 功能模块
├── utils/           # 工具函数
├── logs/            # 日志文件
├── main.py          # 主程序入口
├── requirements.txt # 依赖列表
└── .env.example     # 配置模板
```

## 🔗 相关链接

- [Discord 官方开发者文档](https://discord.com/developers/docs)
- [discord.py-self GitHub](https://github.com/dolfies/discord.py-self)
- [Deepseek AI](https://www.deepseek.com/)
- [OpenAI API](https://platform.openai.com/)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

如果你有好的 AI Prompt 配置，也欢迎分享到 [AI Prompt 优化指南](docs/AI_Prompt优化指南.md)！

## 📜 许可证

本项目仅供学习和研究使用。使用者需自行承担所有风险。

## ⚖️ 免责声明

- 本项目仅用于教育和研究目的
- 使用 selfbot 违反 Discord 服务条款
- 作者不对使用本项目造成的任何后果负责
- 请遵守当地法律法规和 Discord 服务条款

---

**记住**: 安全第一，适度使用！🛡️
