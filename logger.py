"""
logger.py
ثبت تاریخچه مکالمات در یک فایل متنی، برای امکان بازبینی بعدی.
"""

from datetime import datetime


class ConversationLogger:
    def __init__(self, log_file="conversation_log.txt"):
        self.log_file = log_file

    def log(self, sender: str, message: str):
        """یک خط جدید شامل زمان، فرستنده و پیام به فایل لاگ اضافه می‌کنه."""
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{time}] {sender}: {message}\n"
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(line)
        except OSError as e:
            print(f"(هشدار: ثبت لاگ ناموفق بود: {e})")
