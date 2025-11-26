# 📸 OCR Processor - استخراج متن از تصویر

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

ابزار قدرتمند OCR (تشخیص نوری حروف) مبتنی بر پایتون برای استخراج دقیق متن از تصاویر با پشتیبانی کامل از زبان‌های فارسی و انگلیسی.

## ✨ ویژگی‌ها

- 🎯 **استخراج متن دقیق**: استفاده از موتور Tesseract OCR برای تشخیص با کیفیت بالا
- 🔧 **پیش‌پردازش هوشمند**: بهبود خودکار تصویر شامل:
  - بهبود کنتراست (CLAHE)
  - کاهش نویز
  - آستانه‌گذاری برای تشخیص بهتر متن
- 📊 **امتیاز اعتماد**: دریافت امتیاز اعتماد برای هر متن استخراج‌شده
- 🌍 **پشتیبانی چند زبانه**: فارسی، انگلیسی، عربی و ترکیبی
- 💾 **ذخیره خودکار**: ذخیره نتایج در فایل‌های متنی
- 🖥️ **رابط کاربری ساده**: استفاده آسان از طریق خط فرمان یا API

## 📋 نیازمندی‌ها

- Python 3.7 یا بالاتر
- Tesseract OCR Engine
- کتابخانه‌های Python (در `requirements.txt`)

## 🚀 نصب و راه‌اندازی

### 1. کلون کردن مخزن

```bash
git clone https://github.com/yourusername/ocr_p.git
cd ocr_p
```

### 2. نصب وابستگی‌های Python

```bash
pip install -r requirements.txt
```

### 3. نصب Tesseract OCR

#### Windows

1. نصب‌کننده را از [این لینک](https://github.com/UB-Mannheim/tesseract/wiki) دانلود کنید
2. نصب‌کننده را اجرا کنید (مسیر پیش‌فرض: `C:\Program Files\Tesseract-OCR`)
3. برنامه به‌طور خودکار مسیر را تشخیص می‌دهد

#### Linux

```bash
# Ubuntu/Debian
sudo apt-get install tesseract-ocr tesseract-ocr-fas tesseract-ocr-eng

# Fedora
sudo dnf install tesseract tesseract-langpack-fas tesseract-langpack-eng
```

#### macOS

```bash
brew install tesseract tesseract-lang
```

> **نکته**: برای پشتیبانی از فارسی، حتماً بسته زبان فارسی (`tesseract-ocr-fas`) را نصب کنید.

## 💻 نحوه استفاده

### استفاده از خط فرمان

#### روش 1: با وارد کردن مسیر به عنوان آرگومان

```bash
python ocr_processor.py path/to/image.jpg
```

#### روش 2: با درخواست مسیر از کاربر

```bash
python ocr_processor.py
# سپس مسیر تصویر را وارد کنید
```

### استفاده به عنوان ماژول Python

```python
from ocr_processor import OCRProcessor

# مقدار‌دهی اولیه پردازشگر
processor = OCRProcessor()

# استخراج متن ساده
text = processor.extract_text('image.jpg', enhance=True, lang='fas+eng')
print(text)

# استخراج متن با اطلاعات کامل
result = processor.extract_text_with_confidence('image.jpg')
print(f"متن: {result['text']}")
print(f"امتیاز اعتماد: {result['confidence']:.2f}%")
print(f"تعداد کلمات: {result['word_count']}")

# ذخیره در فایل
processor.process_file('image.jpg', output_file='output.txt')
```

### تنظیم مسیر Tesseract دستی (در صورت نیاز)

```python
from ocr_processor import OCRProcessor

# برای ویندوز
processor = OCRProcessor(tesseract_path=r'C:\Program Files\Tesseract-OCR\tesseract.exe')

# برای Linux/macOS
processor = OCRProcessor(tesseract_path='/usr/bin/tesseract')
```

## 📚 API Documentation

### کلاس `OCRProcessor`

#### `__init__(tesseract_path=None)`

مقدار‌دهی اولیه پردازشگر OCR.

**پارامترها:**
- `tesseract_path` (str, optional): مسیر فایل اجرایی Tesseract. در ویندوز اگر مشخص نشود، به‌طور خودکار مسیر پیش‌فرض بررسی می‌شود.

#### `extract_text(image_path, enhance=True, lang='fas+eng')`

استخراج متن از تصویر.

**پارامترها:**
- `image_path` (str): مسیر فایل تصویر
- `enhance` (bool): اعمال پیش‌پردازش برای بهبود دقت (پیش‌فرض: `True`)
- `lang` (str): زبان(های) مورد تشخیص (پیش‌فرض: `'fas+eng'`)

**بازگشت:**
- `str`: متن استخراج‌شده

**مثال:**
```python
text = processor.extract_text('document.jpg', enhance=True, lang='fas+eng')
```

#### `extract_text_with_confidence(image_path, enhance=True, lang='fas+eng')`

استخراج متن با اطلاعات کامل شامل امتیاز اعتماد.

**پارامترها:**
- `image_path` (str): مسیر فایل تصویر
- `enhance` (bool): اعمال پیش‌پردازش (پیش‌فرض: `True`)
- `lang` (str): زبان(های) مورد تشخیص (پیش‌فرض: `'fas+eng'`)

**بازگشت:**
- `dict`: دیکشنری شامل:
  - `text` (str): متن استخراج‌شده
  - `confidence` (float): امتیاز اعتماد میانگین (0-100)
  - `word_count` (int): تعداد کلمات تشخیص‌یافته
  - `details` (dict): داده‌های کامل OCR

**مثال:**
```python
result = processor.extract_text_with_confidence('document.jpg')
print(f"اعتماد: {result['confidence']}%")
```

#### `process_file(image_path, output_file=None, enhance=True, lang='fas+eng')`

پردازش فایل تصویر و ذخیره نتایج.

**پارامترها:**
- `image_path` (str): مسیر فایل تصویر
- `output_file` (str, optional): مسیر فایل خروجی. اگر مشخص نشود، نام فایل به‌صورت خودکار تولید می‌شود.
- `enhance` (bool): اعمال پیش‌پردازش (پیش‌فرض: `True`)
- `lang` (str): زبان(های) مورد تشخیص (پیش‌فرض: `'fas+eng'`)

**بازگشت:**
- `str`: متن استخراج‌شده

## 🌐 گزینه‌های زبان

می‌توانید از کدهای زبان زیر استفاده کنید:

- `'eng'` - فقط انگلیسی
- `'fas'` - فقط فارسی
- `'fas+eng'` - فارسی و انگلیسی (پیش‌فرض)
- `'ara'` - عربی
- `'fas+eng+ara'` - ترکیبی از چند زبان

برای استفاده از زبان‌های دیگر، ابتدا بسته زبان مربوطه را در Tesseract نصب کنید.

## 🎯 نکات برای دقت بیشتر

1. **کیفیت تصویر**: از تصاویر با وضوح بالا استفاده کنید (300+ DPI)
2. **کنتراست**: اطمینان از تفاوت خوب بین متن و پس‌زمینه
3. **زاویه**: متن را افقی نگه دارید (چرخیده نباشد)
4. **پیش‌پردازش**: برای اسناد اسکن‌شده، `enhance=True` را فعال کنید
5. **زبان**: زبان صحیح را برای تشخیص بهتر مشخص کنید

## 🔧 حل مشکلات

### خطا: "Tesseract نصب نشده است"

**راه حل:**
1. مطمئن شوید Tesseract نصب شده است
2. در ویندوز، مسیر را به‌صورت دستی مشخص کنید:
   ```python
   processor = OCRProcessor(tesseract_path=r'C:\Program Files\Tesseract-OCR\tesseract.exe')
   ```
3. در Linux/macOS، مطمئن شوید Tesseract در PATH است

### دقت پایین

**راه حل:**
- پیش‌پردازش را فعال کنید: `enhance=True`
- کیفیت تصویر را بهبود دهید
- زبان صحیح را مشخص کنید
- از تصاویر با وضوح بالا استفاده کنید

### خطا: "فایل پیدا نشد"

**راه حل:**
- مسیر تصویر را بررسی کنید
- از مسیرهای مطلق استفاده کنید
- مطمئن شوید فایل وجود دارد

## 📦 ساختار پروژه

```
ocr_p/
├── ocr_processor.py    # کد اصلی برنامه
├── requirements.txt    # وابستگی‌های Python
└── README.md          # این فایل
```

## 🤝 مشارکت

مشارکت‌ها، پیشنهادات و گزارش باگ‌ها خوش‌آمد هستند! لطفاً:

1. Fork کنید
2. یک شاخه برای ویژگی جدید ایجاد کنید (`git checkout -b feature/AmazingFeature`)
3. تغییرات را commit کنید (`git commit -m 'Add some AmazingFeature'`)
4. به شاخه push کنید (`git push origin feature/AmazingFeature`)
5. یک Pull Request باز کنید

## 📝 مجوز

این پروژه تحت مجوز MIT منتشر شده است. برای جزئیات بیشتر به فایل `LICENSE` مراجعه کنید.

## 🙏 تشکر

- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) - موتور OCR قدرتمند
- [pytesseract](https://github.com/madmaze/pytesseract) - رابط Python برای Tesseract
- [OpenCV](https://opencv.org/) - کتابخانه پردازش تصویر

## 📧 تماس

اگر سوالی دارید یا به کمک نیاز دارید، لطفاً یک Issue در GitHub باز کنید.

---

⭐ اگر این پروژه برایتان مفید بود، لطفاً یک ستاره بدهید!
