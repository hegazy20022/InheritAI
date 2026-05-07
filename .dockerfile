# 1. استخدم نسخة بايثون خفيفة
FROM python:3.10-slim

# 2. حدد مجلد العمل جوه الكونتينر
WORKDIR /app

# 3. انسخ ملف المكتبات أولاً (عشان الـ Caching)
COPY requirements.txt .

# 4. ثبت المكتبات
RUN pip install --no-cache-dir -r requirements.txt

# 5. انسخ كل ملفات المشروع
COPY . .

# 6. افتح بورت 8000 لـ FastAPI
EXPOSE 8000

# 7. أمر تشغيل السيرفر
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
