import pytesseract
import cv2
import numpy as np
from PIL import Image
import os
from pathlib import Path


class OCRProcessor:
    """
    کلاس برای پردازش دقیق OCR روی فایل‌های تصویری.
    از پیش‌پردازش برای دقت بیشتر پشتیبانی می‌کند.
    """
    
    def __init__(self, tesseract_path=None):
        """
        مقدار‌دهی اولیه پردازشگر OCR.
        
        پارامترها:
            tesseract_path: مسیر فایل اجرایی tesseract (در ویندوز ضروری است)
        """
        if tesseract_path:
            pytesseract.pytesseract.tesseract_cmd = tesseract_path
        elif os.name == "nt":  # ویندوز
            # مسیر پیش‌فرض Tesseract در ویندوز
            default_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
            if os.path.exists(default_path):
                pytesseract.pytesseract.tesseract_cmd = default_path
            else:
                # بررسی مسیر جایگزین (32-bit)
                alt_path = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
                if os.path.exists(alt_path):
                    pytesseract.pytesseract.tesseract_cmd = alt_path
    
    def preprocess_image(self, image_path, enhance=True):
        """
        پیش‌پردازش تصویر برای دقت بیشتر OCR.
        
        پارامترها:
            image_path: مسیر فایل تصویر
            enhance: آیا فیلترهای بهبود اعمال شود
            
        بازگشت:
            تصویر پیش‌پردازش‌شده (آرایه numpy)
        """
        # خواندن تصویر
        img = cv2.imread(image_path)
        if img is None:
            raise FileNotFoundError(f"تصویر پیدا نشد: {image_path}")
        
        # تبدیل به تصویر خاکستری
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        if enhance:
            # اعمال CLAHE (بهبود تطبیقی هیستوگرام محدود کنتراست)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            gray = clahe.apply(gray)
            
            # کاهش نویز
            gray = cv2.fastNlMeansDenoising(gray, h=10)
            
            # آستانه‌گذاری برای تشخیص بهتر متن
            _, gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
        
        return gray
    
    def extract_text(self, image_path, enhance=True, lang='fas+eng'):
        """
        استخراج متن از تصویر با استفاده از OCR.
        
        پارامترها:
            image_path: مسیر فایل تصویر
            enhance: آیا پیش‌پردازش اعمال شود
            lang: زبان(های) برای OCR (پیش‌فرض: فارسی + انگلیسی)
                 برای فقط انگلیسی از 'eng'، برای فقط فارسی از 'fas' استفاده کنید
                 
        بازگشت:
            متن استخراج‌شده به‌صورت رشته
        """
        try:
            if enhance:
                processed_img = self.preprocess_image(image_path, enhance=True)
                text = pytesseract.image_to_string(processed_img, lang=lang)
            else:
                text = pytesseract.image_to_string(image_path, lang=lang)
            
            return text.strip()
        
        except Exception as e:
            raise Exception(f"پردازش OCR ناموفق بود: {str(e)}")
    
    def extract_text_with_confidence(self, image_path, enhance=True, lang='fas+eng'):
        """
        استخراج متن با امتیاز اعتماد.
        
        پارامترها:
            image_path: مسیر فایل تصویر
            enhance: آیا پیش‌پردازش اعمال شود
            lang: زبان(های) برای OCR
            
        بازگشت:
            دیکشنری شامل داده‌های متن و اعتماد
        """
        try:
            if enhance:
                processed_img = self.preprocess_image(image_path, enhance=True)
                data = pytesseract.image_to_data(processed_img, lang=lang, output_type=pytesseract.Output.DICT)
            else:
                data = pytesseract.image_to_data(image_path, lang=lang, output_type=pytesseract.Output.DICT)
            
            # استخراج متن و امتیاز اعتماد
            text = ' '.join([word for word in data['text'] if word.strip()])
            confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
            
            avg_confidence = np.mean(confidences) if confidences else 0
            
            return {
                'text': text,
                'confidence': avg_confidence,
                'word_count': len([w for w in data['text'] if w.strip()]),
                'details': data
            }
        
        except Exception as e:
            raise Exception(f"پردازش OCR با امتیاز اعتماد ناموفق بود: {str(e)}")
    
    def process_file(self, image_path, output_file=None, enhance=True, lang='fas+eng'):
        """
        پردازش فایل تصویر و اختیاری ذخیره نتایج در فایل.
        
        پارامترها:
            image_path: مسیر فایل تصویر
            output_file: مسیر اختیاری برای ذخیره متن استخراج‌شده
            enhance: آیا پیش‌پردازش اعمال شود
            lang: زبان(های) برای OCR
            
        بازگشت:
            متن استخراج‌شده
        """
        text = self.extract_text(image_path, enhance=enhance, lang=lang)
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"متن در فایل ذخیره شد: {output_file}")
        
        return text


def main():
    """
    تابع اصلی برای نمایش نحوه استفاده از OCR.
    """
    import sys
    # تنظیم encoding برای console ویندوز
    if sys.platform == 'win32':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
            sys.stderr.reconfigure(encoding='utf-8')
        except:
            pass
    
    # تعیین مسیر پیش‌فرض (مخصوص ویندوز) در صورت موجود بودن
    default_tesseract_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    tesseract_found = False
    
    if os.name == "nt":
        if os.path.exists(default_tesseract_path):
            pytesseract.pytesseract.tesseract_cmd = default_tesseract_path
            tesseract_found = True
        else:
            # بررسی مسیر جایگزین (32-bit)
            alt_path = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
            if os.path.exists(alt_path):
                pytesseract.pytesseract.tesseract_cmd = alt_path
                tesseract_found = True

    # بررسی نصب Tesseract
    if not tesseract_found:
        print("خطا: Tesseract در مسیر پیش‌فرض پیدا نشد")
        print("لطفاً Tesseract را از اینجا نصب کنید: https://github.com/UB-Mannheim/tesseract/wiki")
        print("یا مسیر را به‌صورت دستی در اسکریپت مشخص کنید")
        return
    
    # بررسی نسخه Tesseract با استفاده از subprocess مستقیم
    import subprocess
    try:
        tesseract_cmd = pytesseract.pytesseract.tesseract_cmd
        result = subprocess.run([tesseract_cmd, '--version'], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode != 0:
            raise Exception("Tesseract اجرا نشد")
    except Exception as e:
        print("خطا: Tesseract نصب نشده است یا در PATH نیست")
        print(f"جزئیات خطا: {str(e)}")
        print(f"مسیر تنظیم شده: {pytesseract.pytesseract.tesseract_cmd}")
        print("لطفاً Tesseract را از اینجا نصب کنید: https://github.com/UB-Mannheim/tesseract/wiki")
        return
    
    # دریافت مسیر تصویر از کاربر
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
    else:
        # درخواست آدرس تصویر از کاربر
        image_path = input("لطفاً مسیر فایل تصویر را وارد کنید: ").strip()
        # حذف quotes اگر کاربر آنها را وارد کرده باشد
        if image_path.startswith('"') and image_path.endswith('"'):
            image_path = image_path[1:-1]
        elif image_path.startswith("'") and image_path.endswith("'"):
            image_path = image_path[1:-1]
    
    # بررسی وجود فایل
    if not image_path:
        print("خطا: مسیر تصویر وارد نشد")
        return
    
    if not os.path.exists(image_path):
        print(f"خطا: فایل پیدا نشد: {image_path}")
        return
    
    # مقدار‌دهی اولیه پردازشگر با مسیر صریح
    # استفاده از مسیر تنظیم شده در main
    tesseract_cmd = pytesseract.pytesseract.tesseract_cmd
    # اطمینان از اینکه مسیر تنظیم شده است
    if not tesseract_cmd or not os.path.exists(tesseract_cmd):
        print(f"خطا: مسیر Tesseract نامعتبر است: {tesseract_cmd}")
        return
    # تنظیم مجدد مسیر برای اطمینان
    pytesseract.pytesseract.tesseract_cmd = tesseract_cmd
    processor = OCRProcessor(tesseract_path=tesseract_cmd)
    
    # استخراج متن
    print("در حال پردازش تصویر...")
    text = processor.extract_text(image_path, enhance=True, lang='fas+eng')
    
    print("\n" + "="*50)
    print("متن استخراج‌شده:")
    print("="*50)
    print(text)
    print("="*50)
    
    # دریافت امتیاز اعتماد
    result = processor.extract_text_with_confidence(image_path, enhance=True, lang='fas+eng')
    print(f"\nامتیاز اعتماد میانگین: {result['confidence']:.2f}%")
    print(f"تعداد کلمات تشخیص‌یافته: {result['word_count']}")
    
    # ذخیره در فایل
    output_path = Path(image_path).stem + "_ocr.txt"
    processor.process_file(image_path, output_file=output_path, enhance=True, lang='fas+eng')


if __name__ == "__main__":
    main()
