"""
Discord 发送消息的各种示例
仅供参考，展示不同的发送方式
"""
import discord
import asyncio


# ============================================
# 示例 1: 基础发送
# ============================================
async def example_basic_send(message):
    """最简单的发送方式"""
    await message.channel.send("你好！")


# ============================================
# 示例 2: 带格式的消息
# ============================================
async def example_formatted_send(message):
    """发送带格式的消息"""
    formatted_text = """
**这是粗体**
*这是斜体*
`这是行内代码`
```python
# 这是代码块
def hello():
    print("Hello!")
```
> 这是引用文字
~~这是删除线~~
"""
    await message.channel.send(formatted_text)


# ============================================
# 示例 3: 发送 Embed（富文本卡片）
# ============================================
async def example_embed_send(message):
    """发送漂亮的卡片消息"""
    embed = discord.Embed(
        title="📊 每日报告",
        description="这是一个精美的嵌入式消息",
        color=0x00ff00  # 绿色
    )
    
    # 添加字段
    embed.add_field(name="任务完成", value="✅ 10/10", inline=True)
    embed.add_field(name="活跃度", value="🔥 95%", inline=True)
    
    # 添加图片
    embed.set_thumbnail(url="https://example.com/avatar.png")
    
    # 添加底部信息
    embed.set_footer(text="由 AI 助手生成")
    
    await message.channel.send(embed=embed)


# ============================================
# 示例 4: 回复特定消息
# ============================================
async def example_reply(message):
    """引用回复消息"""
    # 会在你的消息上方显示原消息的引用
    await message.reply("我在回复你的消息！")


# ============================================
# 示例 5: 提及用户
# ============================================
async def example_mention(message):
    """@提及用户"""
    # 会发送通知给被提及的用户
    await message.channel.send(f"{message.author.mention} 你好！需要帮助吗？")


# ============================================
# 示例 6: 发送私信
# ============================================
async def example_dm(message):
    """给用户发私信"""
    try:
        await message.author.send("这是一条私信！")
        # 在频道提示
        await message.channel.send("我已经私信你了，请查收！")
    except discord.Forbidden:
        await message.channel.send("无法发送私信，你可能关闭了私信功能。")


# ============================================
# 示例 7: 发送文件
# ============================================
async def example_send_file(message):
    """发送图片或文件"""
    # 发送本地文件
    file = discord.File("path/to/image.png")
    await message.channel.send("看这张图！", file=file)
    
    # 发送多个文件
    files = [
        discord.File("image1.png"),
        discord.File("image2.png")
    ]
    await message.channel.send("多张图片", files=files)


# ============================================
# 示例 8: 发送带按钮的消息（交互组件）
# ============================================
async def example_send_with_buttons(message):
    """发送带按钮的消息"""
    # 创建按钮
    from discord.ui import Button, View
    
    view = View()
    button1 = Button(label="点我", style=discord.ButtonStyle.primary)
    button2 = Button(label="取消", style=discord.ButtonStyle.secondary)
    
    view.add_item(button1)
    view.add_item(button2)
    
    await message.channel.send("请选择一个选项：", view=view)


# ============================================
# 示例 9: 模拟人类打字并发送
# ============================================
async def example_human_like_send(message, text):
    """
    模拟真人打字并发送
    这是我们机器人使用的方式
    """
    # 1. 计算打字时间（根据消息长度）
    chars_per_second = 5  # 每秒打 5 个字
    typing_time = len(text) / chars_per_second
    typing_time = min(typing_time, 5.0)  # 最多 5 秒
    
    # 2. 显示"正在输入..."状态
    async with message.channel.typing():
        await asyncio.sleep(typing_time)
    
    # 3. 随机延迟（思考时间）
    import random
    await asyncio.sleep(random.uniform(0.5, 2.0))
    
    # 4. 发送消息
    await message.channel.send(text)


# ============================================
# 示例 10: 发送到特定频道
# ============================================
async def example_send_to_specific_channel(client):
    """发送消息到指定频道"""
    # 通过频道 ID 获取频道对象
    channel_id = 123456789  # 替换为实际频道 ID
    channel = client.get_channel(channel_id)
    
    if channel:
        await channel.send("发送到特定频道的消息")
    
    # 或者遍历所有频道
    for guild in client.guilds:
        for channel in guild.text_channels:
            if channel.name == "general":  # 找到名为 general 的频道
                await channel.send("Hi everyone!")


# ============================================
# 示例 11: 批量发送（注意风控！）
# ============================================
async def example_batch_send(channels, text):
    """
    向多个频道发送消息
    ⚠️ 警告：频繁发送容易被检测为垃圾信息
    """
    for channel in channels:
        # 发送消息
        await channel.send(text)
        
        # 重要：每次发送后等待，避免被限流
        await asyncio.sleep(random.uniform(3, 8))


# ============================================
# 示例 12: 编辑已发送的消息
# ============================================
async def example_edit_message(message):
    """编辑已发送的消息"""
    # 先发送一条消息
    sent_message = await message.channel.send("处理中...")
    
    # 等待一会儿
    await asyncio.sleep(2)
    
    # 编辑这条消息
    await sent_message.edit(content="处理完成！✅")


# ============================================
# 示例 13: 删除消息
# ============================================
async def example_delete_message(message):
    """删除消息"""
    # 发送一条消息
    sent_message = await message.channel.send("这条消息 5 秒后会被删除")
    
    # 等待 5 秒
    await asyncio.sleep(5)
    
    # 删除消息
    await sent_message.delete()


# ============================================
# 示例 14: 添加反应（Emoji）
# ============================================
async def example_add_reaction(message):
    """给消息添加表情反应"""
    # 对原消息添加反应
    await message.add_reaction("👍")
    await message.add_reaction("😊")
    await message.add_reaction("🎉")
    
    # 发送确认
    await message.channel.send("我已经给你的消息点赞了！")


# ============================================
# 完整示例：智能聊天机器人的发送流程
# ============================================
async def example_complete_bot_flow(message, ai_response):
    """
    这是我们机器人实际使用的完整流程
    """
    # 1. 计算打字时间
    words = len(ai_response)
    typing_time = min(words / 10, 5)  # 10字/秒，最多5秒
    
    # 2. 显示"正在输入..."
    async with message.channel.typing():
        await asyncio.sleep(typing_time)
    
    # 3. 可能添加 emoji
    import random
    if random.random() < 0.3:  # 30% 概率
        emojis = ['😊', '👍', '😄', '🤔', '😅']
        ai_response += f" {random.choice(emojis)}"
    
    # 4. 思考延迟
    await asyncio.sleep(random.uniform(0.5, 2.0))
    
    # 5. 发送消息
    await message.channel.send(ai_response)
    
    # 6. 记录日志
    print(f"✅ 已回复: {ai_response}")


# ============================================
# 使用示例
# ============================================
"""
在实际的 on_message 事件中使用：

@client.event
async def on_message(message):
    if message.content == "!hello":
        await example_basic_send(message)
    
    elif message.content == "!embed":
        await example_embed_send(message)
    
    elif message.content == "!dm":
        await example_dm(message)
"""
