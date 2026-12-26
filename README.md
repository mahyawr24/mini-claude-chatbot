# Mini Claude — Persian Rule-Based Chatbot

[![Python CI](https://github.com/mahyawr24/mini-claude-chatbot/actions/workflows/python-ci.yml/badge.svg)](https://github.com/mahyawr24/mini-claude-chatbot/actions/workflows/python-ci.yml)

A Persian-language rule-based chatbot built with Python. The project explores intent matching, text normalization, conversational state, API integration, and a desktop interface.

<p align="left">
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/License-MIT-2ea44f" alt="MIT License">
</p>

## Overview

Mini Claude receives Persian messages, normalizes the text, matches user input against predefined intent patterns using `difflib`, and generates an appropriate response. It also includes a weather API integration and conversation-level name memory.

## Features

- 37 intents with more than 240 sentence patterns
- Approximate string matching with Python's `difflib`
- Persian / Arabic character normalization
- Conversation state for remembering the user's name
- Weather lookup through wttr.in
- Basic emotion-oriented responses
- Tkinter graphical interface and command-line interface
- Conversation logging to a local text file (excluded from Git)

## Concepts demonstrated

- Object-oriented programming
- Dictionaries, lists, and JSON data
- Text processing and regular expressions
- Approximate string matching
- File I/O and exception handling
- HTTP requests and external API integration
- GUI event handling with Tkinter

## Project structure

```text
mini-claude-chatbot/
├── chatbot.py
├── gui.py
├── main.py
├── text_processor.py
├── logger.py
├── intents.json
├── tests/
│   └── test_chatbot.py
├── .github/
│   └── workflows/
│       └── python-ci.yml
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── LICENSE
└── README.md
```

## Requirements

- Python 3.9 or newer
- pip
- Internet connection for the weather feature

## Installation

```bash
git clone https://github.com/mahyawr24/mini-claude-chatbot.git
cd mini-claude-chatbot
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

Launch the graphical interface:

```bash
python gui.py
```

Or run the command-line version:

```bash
python main.py
```

## Example interaction

```text
You: سلام
Mini Claude: درود! امروز چه کاری از دستم برمیاد؟

You: اسم من رضاست
Mini Claude: خوشحالم که آشنا شدیم رضا!
```

## Privacy note

Conversation messages are written to a local `conversation_log.txt` file. The log is not encrypted, so avoid entering sensitive personal information. The file is excluded from Git by `.gitignore`.

## Limitations and possible improvements

This is a rule-based educational project, not a generative AI assistant. Its responses depend on the intents and patterns defined in the project data.

Possible next steps include improving contextual follow-up handling, expanding automated tests, and integrating dedicated APIs for recommendations.

## Language

The documentation includes English and Persian sections. Scroll down for the Persian version.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

## Author

Mahyar Shahlou

---

## فارسی

### معرفی

مینی کلود یک چت‌بات فارسی مبتنی بر قوانین است. پیام کاربر را نرمال‌سازی می‌کند، نیت او را با تطبیق تقریبی الگوها تشخیص می‌دهد و پاسخ مناسب تولید می‌کند.

### قابلیت‌ها

- ۳۷ نیت با بیش از ۲۴۰ الگوی جمله
- تشخیص تقریبی ورودی با `difflib`
- نرمال‌سازی حروف فارسی و عربی
- نگهداری نام کاربر در طول مکالمه
- دریافت وضعیت آب‌وهوا از wttr.in
- پاسخ‌های ساده مبتنی بر تشخیص احساسات
- رابط گرافیکی Tkinter و نسخه خط فرمان
- ثبت محلی تاریخچه مکالمات در فایل متنی (این فایل در Git ذخیره نمی‌شود)

### نصب و اجرا

ابتدا مخزن را دریافت و محیط مجازی را ایجاد کنید:

```bash
git clone https://github.com/mahyawr24/mini-claude-chatbot.git
cd mini-claude-chatbot
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

برای اجرای رابط گرافیکی:

```bash
python gui.py
```

برای اجرای نسخه خط فرمان:

```bash
python main.py
```

### نکته حریم خصوصی

پیام‌های مکالمه در فایل محلی `conversation_log.txt` به‌صورت متن ساده ذخیره می‌شوند و رمزگذاری نشده‌اند؛ بنابراین اطلاعات حساس را وارد نکنید. این فایل با `.gitignore` از مخزن Git خارج شده است.

### مفاهیم استفاده‌شده

برنامه‌نویسی شیءگرا، ساختارهای داده، JSON، پردازش متن، عبارت‌های منظم، تطبیق تقریبی رشته‌ها، مدیریت فایل و خطا، ارتباط HTTP و ساخت رابط گرافیکی.

### مجوز

این پروژه تحت مجوز MIT منتشر شده است.

### نویسنده

Mahyar Shahlou
