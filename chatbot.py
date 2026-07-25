"""
chatbot.py
کلاس اصلی چت‌بات 

معماری:
    پیام کاربر -> پاک‌سازی متن -> تشخیص نیت (با difflib) -> انتخاب پاسخ -> بازگرداندن پاسخ
"""

import json
import os
import random
import difflib
import requests
from datetime import datetime

from text_processor import clean_text, extract_name
from logger import ConversationLogger

# پوشه‌ای که خود فایل chatbot.py توش قرار داره (مستقل از جایی که برنامه اجرا می‌شه)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class ChatBot:
    def __init__(self, intents_file=None, log_file=None):
        self.bot_name = "مینی کلود"
        self.user_name = None
        self.message_count = 0
        self.session_start = datetime.now()
        self.conversation_history = []  # لیستی از دیکشنری {user, bot}

        # اگه مسیر داده نشده باشه، از مسیر مطلق کنار خود chatbot.py استفاده کن
        if intents_file is None:
            intents_file = os.path.join(BASE_DIR, "intents.json")
        if log_file is None:
            log_file = os.path.join(BASE_DIR, "conversation_log.txt")

        self.intents = self._load_intents(intents_file)
        self.logger = ConversationLogger(log_file)

    # ---------- بارگذاری داده ----------
    def _load_intents(self, path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data["intents"]
        except FileNotFoundError:
            raise FileNotFoundError(f"فایل پایگاه دانش '{path}' پیدا نشد!")
        except (json.JSONDecodeError, KeyError) as e:
            raise ValueError(f"فایل intents.json معتبر نیست: {e}")

    # ---------- تشخیص نیت با difflib ----------
    def _match_intent(self, cleaned_text):
        """
        متن پاک‌سازی‌شده رو با تمام الگوهای همه نیت‌ها مقایسه می‌کنه
        و نزدیک‌ترین تطابق رو با استفاده از difflib پیدا می‌کنه.
        """
        best_tag = None
        best_ratio = 0.0
        cutoff = 0.6  # حداقل درصد شباهت قابل قبول

        for intent in self.intents:
            patterns = intent.get("patterns", [])
            for pattern in patterns:
                cleaned_pattern = clean_text(pattern)
                # روش ۱: شباهت کامل کل جمله
                ratio = difflib.SequenceMatcher(None, cleaned_text, cleaned_pattern).ratio()

            
                if ratio > best_ratio:
                    best_ratio = ratio
                    best_tag = intent["tag"]

        if best_ratio >= cutoff:
            return best_tag
        return "unclear"

    def _get_intent_by_tag(self, tag):
        for intent in self.intents:
            if intent["tag"] == tag:
                return intent
        return None

    # ---------- اتصال به API واقعی آب‌وهوا (wttr.in) ----------
    def _get_weather(self, city="Tehran"):
        """
        داده آب‌وهوای لحظه‌ای رو از wttr.in می‌گیره.
        در صورت هر نوع خطا (نبود اینترنت، خطای سرور، پاسخ ناقص)
        یه پیام مناسب به‌جای کرش کردن برنامه برمی‌گردونه.
        """
        url = f"https://wttr.in/{city}?format=j1&lang=fa"

        try:
            response = requests.get(url, timeout=5)

            if response.status_code != 200:
                return "متاسفانه الان نتونستم به سرویس آب‌وهوا وصل بشم."

            data = response.json()
            current = data["current_condition"][0]
            temp_c = current["temp_C"]
            feels_like = current["FeelsLikeC"]

            # ترجمه فارسی وضعیت هوا اگه در دسترس باشه، وگرنه انگلیسی
            if "lang_fa" in current and current["lang_fa"]:
                description = current["lang_fa"][0]["value"]
            else:
                description = current["weatherDesc"][0]["value"]

            return (
                f"وضعیت آب‌وهوای {city}: {description}، "
                f"دمای {temp_c} درجه سانتی‌گراد (احساس دما: {feels_like} درجه)."
            )

        except requests.exceptions.Timeout:
            return "سرویس آب‌وهوا خیلی طول کشید جواب بده، دوباره امتحان کن."
        except requests.exceptions.RequestException:
            return "به نظر میاد اینترنت وصل نیست یا سرویس آب‌وهوا در دسترس نیست."
        except (KeyError, IndexError, ValueError):
            return "داده‌ای که از سرویس آب‌وهوا اومد قابل پردازش نبود."

    def _extract_city(self, cleaned_text):
        """اگه اسم یکی از این شهرها تو متن کاربر بود، همون رو برمی‌گردونه، وگرنه تهران."""
        known_cities = {
            "تهران": "Tehran", "مشهد": "Mashhad", "اصفهان": "Isfahan",
            "شیراز": "Shiraz", "تبریز": "Tabriz", "کرج": "Karaj",
            "اهواز": "Ahvaz", "قم": "Qom", "یزد": "Yazd", "رشت": "Rasht",
            "همدان": "Hamedan", "کرمان": "Kerman", "ارومیه": "Urmia",
            "زاهدان": "Zahedan", "بندرعباس": "Bandar Abbas", "ساری": "Sari",
            "کرمانشاه": "Kermanshah", "اردبیل": "Ardabil", "قزوین": "Qazvin",
            # کاربر ممکنه اسم شهر رو مستقیم انگلیسی هم تایپ کنه
            "tehran": "Tehran", "mashhad": "Mashhad", "isfahan": "Isfahan",
            "shiraz": "Shiraz", "tabriz": "Tabriz", "karaj": "Karaj",
            "ahvaz": "Ahvaz", "qom": "Qom", "yazd": "Yazd", "rasht": "Rasht",
            "hamedan": "Hamedan", "hamadan": "Hamedan",
        }
        # طولانی‌ترین اسم منطبق رو انتخاب می‌کنیم تا با اسامی ترکیبی اشتباه نگیره
        matches = [fa for fa in known_cities if fa in cleaned_text]
        if matches:
            best_match = max(matches, key=len)
            return known_cities[best_match]
        return "Tehran"

    # ---------- ساخت پاسخ ----------
    def best_response(self, user_text: str) -> str:
        self.message_count += 1
        cleaned = clean_text(user_text)

        # حالت خاص ۱: کاربر می‌پرسه اسمش چیه (باید قبل از تشخیص «معرفی اسم» چک بشه)
        if "اسم من چیه" in cleaned or "اسمم چیه" in cleaned or "من چه اسمی دارم" in cleaned:
            if self.user_name:
                response = f"اسمت {self.user_name}ه! یادمه :)"
            else:
                response = "هنوز نگفتی اسمت چیه. می‌خوای بگی؟"
            self._save_turn(user_text, response)
            return response

        # حالت خاص ۲: کاربر داره اسمش رو معرفی می‌کنه
        possible_name = extract_name(cleaned)
        if possible_name:
            self.user_name = possible_name
            response = f"خوشحالم که آشنا شدیم {self.user_name}! از این به بعد به اسمت صدات می‌زنم."
            self._save_turn(user_text, response)
            return response

        # تشخیص نیت با difflib
        tag = self._match_intent(cleaned)

        # حالت خاص ۳: سوال آب‌وهوا -> اتصال به API واقعی به‌جای پاسخ ثابت
        if tag == "weather_chat":
            city = self._extract_city(cleaned)
            response = self._get_weather(city)
            self._save_turn(user_text, response)
            return response

        intent = self._get_intent_by_tag(tag)

        response = random.choice(intent["responses"])

        # پاسخ‌های دینامیک (جایگزینی {time} و {date})
        response = response.replace("{time}", datetime.now().strftime("%H:%M"))
        response = response.replace("{date}", datetime.now().strftime("%Y/%m/%d"))

        # اگه اسم کاربر رو می‌دونیم، گاهی به‌صورت شخصی‌سازی‌شده صداش کنیم
        if self.user_name and tag == "greeting":
            response = f"{self.user_name} جان، {response}"

        self._save_turn(user_text, response)
        return response

    def _save_turn(self, user_text, bot_response):
        self.conversation_history.append({"user": user_text, "bot": bot_response})
        self.logger.log("کاربر", user_text)
        self.logger.log(self.bot_name, bot_response)

    def get_summary(self):
        """خلاصه‌ای از وضعیت مکالمه (برای دمو یا دیباگ)."""
        duration = datetime.now() - self.session_start
        return (
            f"نام کاربر: {self.user_name or 'نامشخص'}\n"
            f"تعداد پیام‌ها: {self.message_count}\n"
            f"مدت مکالمه: {duration.seconds} ثانیه"
        )
