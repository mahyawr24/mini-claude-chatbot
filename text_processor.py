"""
text_processor.py
ماژول پردازش و پاک‌سازی متن ورودی کاربر.
"""

import re

# نگاشت کاراکترهای عربی رایج به معادل فارسی‌شون
# (خیلی از کیبوردهای ویندوز به‌جای حروف فارسی، شکل عربی رو تایپ می‌کنن)
ARABIC_TO_PERSIAN = {
    "ي": "ی",  
    "ك": "ک",  
    "ة": "ه", 
    "ٱ": "ا",
     "ـ": "",  
}


def normalize_persian(text: str) -> str:
    """کاراکترهای عربی رایج رو به معادل فارسی‌شون تبدیل می‌کنه."""
    for arabic_char, persian_char in ARABIC_TO_PERSIAN.items():
        text = text.replace(arabic_char, persian_char)
    return text


def collapse_repeated_chars(text: str) -> str:
    """
    حروف کشیده‌شده مثل 'جوووووووک' رو به حالت عادی 'جوک' برمی‌گردونه.
    هر حرفی که ۳ بار یا بیشتر پشت سر هم تکرار بشه، به یک حرف تبدیل می‌شه.
    """
    return re.sub(r"(.)\1{2,}", r"\1", text)


def clean_text(text: str) -> str:
    """
    متن ورودی کاربر رو پاک‌سازی می‌کنه:
    - نرمال‌سازی کاراکترهای عربی/فارسی (ي -> ی، ك -> ک)
    - جمع کردن حروف کشیده‌شده (جوووووک -> جوک)
    - حذف فاصله‌های اضافه ابتدا/انتها
    - کوچک کردن حروف انگلیسی (اگر باشه)
    - حذف علائم نگارشی رایج فارسی و انگلیسی
    """
    if not text:
        return ""
    text = text.lower()
    text = text.strip()
    text = normalize_persian(text)
    text = collapse_repeated_chars(text)

    # حذف علائم نگارشی (فارسی و انگلیسی)، اعداد و نویسه‌های خاص حفظ می‌شن
    punctuation_pattern = r"[!\"#$%&'()*+,\-./:;<=>?@\[\]^_`{|}~؟،؛«»]"
    text = re.sub(punctuation_pattern, " ", text)

    # جمع کردن فاصله‌های چندتایی به یک فاصله
    text = re.sub(r"\s+", " ", text).strip()

    return text


def extract_name(text: str):
    """
    تلاش می‌کنه اسم کاربر رو استخراج کنه
    اگه چیزی پیدا نشد None برمی‌گردونه.
    """
    patterns = [
        r"اسم\s*م(?:ن)?\s*(\S+)",
        r"من\s+(\S+)\s+هستم",
        r"اسمم\s+(\S+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            name = match.group(1)
           
            name = re.sub(r"(ست|ه)$", "", name)
            return name.strip()
    return None
