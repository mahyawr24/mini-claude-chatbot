"""
main.py
نقطه‌ی شروع برنامه — رابط کاربری خط فرمان (CLI) برای چت‌بات.
"""

from chatbot import ChatBot


def main():
    try:
        bot = ChatBot()
    except (FileNotFoundError, ValueError) as e:
        print(f"خطا در راه‌اندازی چت‌بات: {e}")
        return

    print(f"{bot.bot_name}: سلام! من اینجام تا باهات چت کنم.")
    print("(برای خروج بنویس: خروج)")
    print("-" * 40)

    while True:
        user_input = input("شما: ").strip()

        if not user_input:
            continue

        if user_input in ("خروج", "exit", "quit"):
            print(f"{bot.bot_name}: خداحافظ! امیدوارم بازم بیای.")
            print("\n--- خلاصه مکالمه ---")
            print(bot.get_summary())
            break

        response = bot.best_response(user_input)
        print(f"{bot.bot_name}: {response}")


if __name__ == "__main__":
    main()
