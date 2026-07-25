"""
gui.py
رابط گرافیکی چت‌بات با Tkinter — راه‌حل مشکل نمایش نادرست فارسی در ترمینال.
"""

import tkinter as tk
from tkinter import font as tkfont

from chatbot import ChatBot

# از قالب رنگی claude استفاده کردم
CREAM = "#faf9f5"   
DARK = "#141413"    
ORANGE = "#d97757" 
BLUE = "#6a9bcc"   
GREEN = "#788c5d"   
TEXT_ON_LIGHT = DARK   
TEXT_ON_DARK = CREAM 

FONT = "Tahoma"


class ChatBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("مینی کلود")
        self.root.geometry("500x700")
        self.root.configure(bg=CREAM)

        self.chat_font = tkfont.Font(family=FONT, size=11)
        self.bold_font = tkfont.Font(family=FONT, size=11, weight="bold")

        try:
            self.bot = ChatBot()
        except (FileNotFoundError, ValueError) as e:
            self._show_startup_error(str(e))
            return

        self._build_widgets()
        self._display_message(self.bot.bot_name, "سلام! من اینجام تا باهات چت کنم. ")

    def _show_startup_error(self, message):
        label = tk.Label(
            self.root, text=f"خطا در راه‌اندازی چت‌بات:\n{message}",
            fg="#c1440e", bg=CREAM, font=self.chat_font, wraplength=400
        )
        label.pack(expand=True)

    def _build_widgets(self):
        # ---------- ناحیه نمایش تاریخچه چت ----------
        chat_frame = tk.Frame(self.root, bg=CREAM)
        chat_frame.pack(fill="both", expand=True, padx=10, pady=(10, 0))

        scrollbar = tk.Scrollbar(chat_frame)
        scrollbar.pack(side="right", fill="y")

        self.chat_display = tk.Text(
            chat_frame,
            wrap="word",
            font=self.chat_font,
            state="disabled",
            bg=CREAM,
            fg=TEXT_ON_LIGHT,
            relief="flat",
            insertbackground=TEXT_ON_LIGHT,
            yscrollcommand=scrollbar.set,
        )
        self.chat_display.pack(fill="both", expand=True)
        scrollbar.config(command=self.chat_display.yview)

        # تگ‌های رنگی/تراز برای پیام کاربر و بات (راست‌چین برای فارسی)
        self.chat_display.tag_configure("user", justify="right", foreground=BLUE,
                                          font=self.bold_font)
        self.chat_display.tag_configure("bot", justify="right", foreground=TEXT_ON_LIGHT,
                                          font=self.chat_font)
        self.chat_display.tag_configure("bot_name", justify="right", foreground=ORANGE,
                                          font=self.bold_font)

        # ---------- ناحیه ورودی پیام ----------
        input_frame = tk.Frame(self.root, bg=CREAM)
        input_frame.pack(fill="x", padx=10, pady=10)

        self.entry = tk.Entry(
            input_frame, font=self.chat_font, justify="right",
            bg="white", fg=TEXT_ON_LIGHT, relief="flat", insertbackground=TEXT_ON_LIGHT,
            highlightthickness=1, highlightbackground=ORANGE, highlightcolor=ORANGE,
        )
        self.entry.pack(side="right", fill="x", expand=True, ipady=6)
        self.entry.bind("<Return>", lambda event: self._send_message())
        self.entry.focus()

        send_button = tk.Button(
            input_frame, text="ارسال", font=self.chat_font,
            bg=ORANGE, fg=CREAM, activebackground=GREEN, activeforeground=CREAM,
            relief="flat", cursor="hand2", command=self._send_message
        )
        send_button.pack(side="left", padx=(0, 8))

    def _send_message(self):
        user_text = self.entry.get().strip()
        if not user_text:
            return

        self.entry.delete(0, tk.END)
        self._display_message("شما", user_text, is_user=True)

        if user_text in ("خروج", "exit", "quit"):
            self._display_message(self.bot.bot_name, "خداحافظ! امیدوارم بازم بیای.")
            self.entry.config(state="disabled")
            return

        response = self.bot.best_response(user_text)
        self._display_message(self.bot.bot_name, response)

    def _display_message(self, sender, message, is_user=False):
        self.chat_display.config(state="normal")
        name_tag = "user" if is_user else "bot_name"
        body_tag = "user" if is_user else "bot"

        self.chat_display.insert(tk.END, f"{sender}:\n", name_tag)
        self.chat_display.insert(tk.END, f"{message}\n\n", body_tag)
        self.chat_display.config(state="disabled")
        self.chat_display.see(tk.END)  # اسکرول خودکار به آخرین پیام


def main():
    root = tk.Tk()
    app = ChatBotGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
