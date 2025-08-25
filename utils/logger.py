# utils/logger.py
import datetime

# Supported log levels and emojis
LEVELS = {
    "INFO": "ℹ️",
    "WARN": "⚠️",
    "ERROR": "❌",
    "DEBUG": "🐞"
}

# Default minimum level
MIN_LEVEL = "INFO"
ORDER = ["DEBUG", "INFO", "WARN", "ERROR"]  # priority order

def set_level(level: str):
    """Change the minimum log level dynamically"""
    global MIN_LEVEL
    if level.upper() in ORDER:
        MIN_LEVEL = level.upper()

def log(level: str, message: str):
    """
    Log with timestamp, level, and emoji.
    Example:
    2025-08-24 13:22:10 [INFO] ℹ️ Agent started
    """
    level = level.upper()
    if ORDER.index(level) < ORDER.index(MIN_LEVEL):
        return  # skip messages below min level

    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    icon = LEVELS.get(level, "")
    print(f"{ts} [{level}] {icon} {message}")
