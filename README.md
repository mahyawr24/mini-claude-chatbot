# Mini Claude — Persian Rule-Based Chatbot

<p align="center">
  <a href="#english">English</a> •
  <a href="#فارسی">فارسی</a>
</p>

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

---

<a id="english"></a>
## 🇬🇧 English

Final project for the Programming Languages Lab course — Language chosen: **Python**

### Introduction

**Mini Claude** is a Persian-language rule-based chatbot that receives a user's message, detects
their intent using approximate string matching (`difflib`), and returns an appropriate response.
The bot is also connected to a real weather API and can remember the user's name throughout the
conversation.

### Features

- 🎯 **37 different intents** with 240+ sentence patterns (greetings, jokes, poetry, sports, emotion detection, and more)
- 🧠 **Conversation memory** — remembers the user's name during the chat
- 🌦️ **Real weather API integration** (wttr.in) with full error handling
- 😊 **User emotion detection** (happiness, sadness, upset, anger) with empathetic responses
- 🎬 **Movie, series, and book recommendations** (10 items each)
- 🔤 **Arabic/Persian keyboard normalization** and repeated-character collapsing
- 🖥️ **Graphical interface with Tkinter** (solves the Persian text rendering issue in terminals)

### Why Python?

- Simple, readable syntax, well suited for educational projects
- Powerful standard library (`json`, `difflib`, `re`, `datetime`, `os`) with no third-party packages needed for most features
- Fast development and easy testing
- Rich ecosystem for tasks like API integration (`requests`) and GUI development (`tkinter`)

### Project Structure

```
chatbot_project/
│
├── main.py             # Application entry point (command-line interface)
├── gui.py                # Graphical interface with Tkinter (recommended)
├── chatbot.py              # Main ChatBot class and intent-detection logic
├── text_processor.py         # Text cleaning, normalization, and name extraction
├── logger.py                   # Conversation history logging
├── intents.json                  # Knowledge base (37 intents, 240+ patterns and responses)
├── requirements.txt                 # Dependencies
├── .gitignore                         # Files/folders ignored by Git
├── LICENSE                              # MIT License
└── README.md                              # This file
```

### Installation & Setup

```bash
# Clone the repository
git clone <your-github-repo-url>
cd chatbot_project

# Create a virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate
# Activate it (macOS/Linux)
source venv/bin/activate

# Install dependencies (requests library for the weather API)
pip install -r requirements.txt

# Run the app (GUI version - recommended)
python gui.py

# Or run the command-line version
python main.py
```

### Usage Example

```
You: سلام
Mini Claude: درود! امروز چه کاری از دستم برمیاد؟

You: اسم من رضاست
Mini Claude: خوشحالم که آشنا شدیم رضا! از این به بعد به اسمت صدات می‌زنم.

You: امروز خیلی خوشحالم
Mini Claude: وای چه خوب! خیلی خوشحالم که حالت خوبه. چی باعث این خوشحالی شده؟

You: هوای تهران چطوره؟
Mini Claude: وضعیت آب‌وهوای Tehran: صاف، دمای ۲۸ درجه سانتی‌گراد...

You: خروج
```

### Python Concepts Used

| Concept | Description |
|---|---|
| Object-Oriented Programming (OOP) | `ChatBot` and `ChatBotGUI` classes hold application state |
| Dictionaries & Lists | `intents.json` data structure and conversation history |
| Regular Expressions | Name extraction, text normalization, collapsing elongated letters |
| difflib | Approximate matching of user sentences against known patterns |
| File I/O | Reading `intents.json` and writing conversation logs |
| Exception Handling | Handling missing files, invalid JSON, lost internet connection |
| `datetime` module | Answering time and date questions |
| `random` module | Randomly picking among multiple possible responses |
| `requests` library + external API | Fetching real, live weather data from wttr.in |
| `tkinter` | Building a full GUI with event handling |

### Testing the Project

```python
from chatbot import ChatBot

bot = ChatBot()
print(bot.best_response("سلام"))
print(bot.best_response("اسم من علی است"))
print(bot.best_response("ساعت چنده"))
```

### Future Improvements

- Conversation context memory, so the bot can understand user corrections (e.g., "No, I meant Hamedan, not Tehran")
- Connecting to a real movie/book API instead of a fixed list
- Multi-language support

### License

This project is licensed under the [MIT License](LICENSE).

### Author

Mahyar Shahlou

---

<a id="فارسی"></a>
## 🇮🇷 فارسی

پروژه پایانی درس آزمایشگاه زبان‌های برنامه‌نویسی — زبان انتخابی: **پایتون**

### معرفی

**مینی کلود** یک چت‌بات فارسی‌زبان مبتنی بر قوانینه که پیام کاربر رو دریافت کرده، با استفاده از
تطبیق تقریبی رشته‌ها (`difflib`) نیت (Intent) کاربر رو تشخیص می‌ده و پاسخ مناسب رو برمی‌گردونه.
بات به یه API واقعی آب‌وهوا هم وصله و قابلیت به‌خاطر سپردن نام کاربر در طول مکالمه رو داره.

### ویژگی‌ها

- 🎯 **۳۷ نیت مختلف** با بیش از ۲۴۰ الگوی جمله (احوال‌پرسی، جوک، شعر، ورزش، تشخیص احساسات و...)
- 🧠 **حافظه مکالمه** — به‌خاطر سپردن نام کاربر در طول گفتگو
- 🌦️ **اتصال به API واقعی آب‌وهوا** (wttr.in) با مدیریت خطای کامل
- 😊 **تشخیص احساسات کاربر** (خوشحالی، غم، ناراحتی، خشم) و پاسخ همدلانه متناسب
- 🎬 **پیشنهاد فیلم، سریال و کتاب** (هرکدوم ۱۰ مورد)
- 🔤 **نرمال‌سازی کیبورد عربی/فارسی** و جمع کردن حروف کشیده‌شده
- 🖥️ **رابط گرافیکی با Tkinter** (راه‌حل مشکل نمایش فارسی در ترمینال)

### چرا پایتون؟

- سینتکس ساده و خوانا، مناسب برای پروژه‌های آموزشی
- کتابخانه‌های استاندارد قدرتمند (`json`, `difflib`, `re`, `datetime`, `os`) بدون نیاز به نصب پکیج جانبی برای اکثر قابلیت‌ها
- امکان توسعه سریع و تست آسان
- اکوسیستم غنی برای کارهایی مثل اتصال به API (`requests`) و رابط گرافیکی (`tkinter`)

### ساختار پروژه

```
chatbot_project/
│
├── main.py             # نقطه شروع برنامه (رابط خط فرمان)
├── gui.py                # رابط گرافیکی با Tkinter (پیشنهادی)
├── chatbot.py              # کلاس اصلی ChatBot و منطق تشخیص نیت
├── text_processor.py         # پاک‌سازی متن، نرمال‌سازی و استخراج نام کاربر
├── logger.py                   # ثبت تاریخچه مکالمات در فایل
├── intents.json                  # پایگاه دانش (۳۷ نیت، ۲۴۰+ الگو و پاسخ)
├── requirements.txt                 # وابستگی‌ها
├── .gitignore                         # فایل‌ها/پوشه‌های نادیده‌گرفته‌شده توسط Git
├── LICENSE                              # مجوز MIT
└── README.md                              # همین فایل
```

### نصب و راه‌اندازی

```bash
# کلون کردن مخزن
git clone <آدرس-مخزن-گیت‌هاب>
cd chatbot_project

# ساخت محیط مجازی
python -m venv venv

# فعال‌سازی (ویندوز)
venv\Scripts\activate
# فعال‌سازی (مک/لینوکس)
source venv/bin/activate

# نصب وابستگی‌ها (کتابخانه requests برای اتصال به API آب‌وهوا)
pip install -r requirements.txt

# اجرای برنامه (نسخه رابط گرافیکی - پیشنهادی)
python gui.py

# یا اجرای نسخه خط فرمان
python main.py
```

### نحوه استفاده

پس از اجرا، کافیست با بات به فارسی چت کنید:

```
شما: سلام
مینی کلود: درود! امروز چه کاری از دستم برمیاد؟

شما: اسم من رضاست
مینی کلود: خوشحالم که آشنا شدیم رضا! از این به بعد به اسمت صدات می‌زنم.

شما: امروز خیلی خوشحالم
مینی کلود: وای چه خوب! خیلی خوشحالم که حالت خوبه. چی باعث این خوشحالی شده؟

شما: هوای تهران چطوره؟
مینی کلود: وضعیت آب‌وهوای Tehran: صاف، دمای ۲۸ درجه سانتی‌گراد...

شما: خروج
```

### مفاهیم پایتون استفاده‌شده

| مفهوم | توضیح |
|---|---|
| شیء‌گرایی (OOP) | کلاس‌های `ChatBot` و `ChatBotGUI` وضعیت برنامه رو نگه می‌دارن |
| دیکشنری و لیست | ساختار داده `intents.json` و تاریخچه مکالمه |
| Regular Expression | استخراج نام کاربر، نرمال‌سازی متن، جمع کردن حروف کشیده |
| difflib | تطبیق تقریبی جملات کاربر با الگوهای موجود |
| مدیریت فایل (File I/O) | خواندن `intents.json` و نوشتن لاگ مکالمات |
| مدیریت خطا (Exception Handling) | مدیریت فایل ناموجود، JSON نامعتبر، قطع اینترنت |
| ماژول `datetime` | پاسخ‌گویی به سوالات ساعت و تاریخ |
| ماژول `random` | انتخاب تصادفی از میان چند پاسخ ممکن |
| کتابخانه `requests` + API خارجی | دریافت آب‌وهوای واقعی و لحظه‌ای از سرویس wttr.in |
| `tkinter` | ساخت رابط گرافیکی کامل با مدیریت رویداد |

### تست پروژه

```python
from chatbot import ChatBot

bot = ChatBot()
print(bot.best_response("سلام"))
print(bot.best_response("اسم من علی است"))
print(bot.best_response("ساعت چنده"))
```

### توسعه‌های آینده

- حافظه‌ی زمینه‌ی مکالمه، تا بات بتونه تصحیح کاربر رو بفهمه (مثلاً «نه، همدان رو گفتم نه تهران»)
- اتصال به API فیلم/کتاب واقعی به‌جای لیست ثابت
- پشتیبانی از چندین زبان

### مجوز

این پروژه تحت مجوز [MIT](LICENSE) منتشر شده است.

### نویسنده

Mahyar Shahlou
