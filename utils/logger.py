"""
日志工具模块
提供结构化日志记录，支持彩色输出和敏感信息脱敏
"""
import logging
import os
from logging.handlers import RotatingFileHandler
import colorlog
import re


def sanitize_token(text: str) -> str:
    """
    脱敏 Discord Token
    将 token 中间部分替换为星号
    """
    # Discord token 格式通常为 base64 编码的长字符串
    pattern = r'([MN][A-Za-z\d]{23}\.[\w-]{6}\.[\w-]{27})'
    
    def replace_token(match):
        token = match.group(1)
        # 保留前6位和后4位，中间用*代替
        return f"{token[:6]}{'*' * 20}{token[-4:]}"
    
    return re.sub(pattern, replace_token, text)


class SanitizingFormatter(colorlog.ColoredFormatter):
    """自定义格式化器，自动脱敏敏感信息"""
    
    def format(self, record):
        # 先使用父类格式化
        formatted = super().format(record)
        # 脱敏 token
        return sanitize_token(formatted)


def setup_logger(name: str, log_file: str, log_level: str = "INFO") -> logging.Logger:
    """
    设置日志记录器
    
    Args:
        name: 日志记录器名称
        log_file: 日志文件路径
        log_level: 日志级别
    
    Returns:
        配置好的日志记录器
    """
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # 避免重复添加处理器
    if logger.handlers:
        return logger
    
    # 确保日志目录存在
    log_dir = os.path.dirname(log_file)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)
    
    # 控制台处理器（彩色输出）
    console_handler = colorlog.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_format = SanitizingFormatter(
        '%(log_color)s%(asctime)s [%(levelname)s] %(name)s: %(message)s%(reset)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        log_colors={
            'DEBUG': 'cyan',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'red,bg_white',
        }
    )
    console_handler.setFormatter(console_format)
    
    # 文件处理器（带日志轮转）
    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=10 * 1024 * 1024,  # 10MB
        backupCount=5,
        encoding='utf-8'
    )
    file_handler.setLevel(getattr(logging, log_level.upper()))
    file_format = logging.Formatter(
        '%(asctime)s [%(levelname)s] %(name)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_format)
    
    # 添加处理器
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger


def get_logger(name: str) -> logging.Logger:
    """获取日志记录器（简化接口）"""
    return logging.getLogger(name)
