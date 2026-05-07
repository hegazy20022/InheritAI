# InheritAI ⚖️ - Smart Inheritance System

**InheritAI** is an advanced AI-powered assistant (RAG - Retrieval-Augmented Generation) designed to answer Islamic inheritance (Mawarith) questions with high precision. It relies exclusively on trusted jurisprudential references, such as the book "Inheritance in Islamic Sharia" by Sheikh Al-Sabouni.

---

##  Key Features
- **Reliable Answers**: Grounded in authentic Islamic texts to ensure accuracy and prevent AI hallucinations.
- **Step-by-Step Calculation**: Solves complex inheritance math problems step-by-step based on Sharia rules.
- **Modern User Interface**: A clean, interactive chat interface powered by **Streamlit**.
- **Arabic NLP Support**: Specially optimized to understand complex Fiqh (jurisprudence) terminology.
- **Blazing Fast**: Powered by **Llama-3** on **Groq Cloud** for near-instant responses.

---

## Tech Stack

### **Backend**
- **Python 3.10+**: Core programming language.
- **FastAPI**: High-performance API framework.
- **LangChain**: Orchestration framework for RAG and LLM workflows.
- **Groq Cloud (Llama-3)**: State-of-the-art LLM for generating scholarly responses.
- **HuggingFace Embeddings**: For deep semantic understanding of texts.
- **ChromaDB**: High-performance Vector Database for fast information retrieval.

### **Frontend**
- **Streamlit**: For creating an interactive and intuitive Chatbot UI.

---

##  Getting Started

### 1. Install Dependencies
Open your terminal and run:
`ash
pip install -r requirements.txt
`

### 2. Configure Environment Variables
Create a .env file in the root directory and add your Groq API Key:
`env
GROQ_API_KEY=your_api_key_here
`

### 3. Run the Backend (FastAPI)
`ash
uvicorn app.main:app --reload
`

### 4. Run the Frontend (Streamlit)
In a new terminal window, run:
`ash
streamlit run ui.py
`

---

## Project Structure
`	ext
InheritAI/
├── app/
│   ├── core/          # Configuration (API Keys, Config)
│   ├── services/      # RAG Search Logic
│   └── main.py        # FastAPI Entry Point
├── data/              # Islamic Texts & References (TXT/PDF)
├── ui.py              # Streamlit User Interface
├── requirements.txt   # Dependencies
└── .env               # Secret Keys
`

---

##  Disclaimer
This system is an educational tool and does not replace consulting qualified Islamic scholars for real-life legal matters.

---
Developed by **abdulrahman hegazy** 

<br>
<br>

---
---

# InheritAI  - نظام المواريث الذكي

**InheritAI** هو مساعد ذكي متطور يعتمد على تقنيات الذكاء الاصطناعي (RAG - Retrieval-Augmented Generation) للإجابة على مسائل المواريث الشرعية بدقة عالية، مستنداً حصرياً إلى مراجع فقهية موثوقة مثل كتاب "المواريث في الشريعة الإسلامية" للشيخ الصابوني.

---

## ✨ المميزات الرئيسية
- **إجابات موثوقة**: يعتمد النظام على استخراج النصوص من أمهات الكتب الفقهية لضمان الدقة وعدم "الهلوسة" (Hallucination).
- **تحليل المسائل الحسابية**: يقوم النظام بحل المسائل الحسابية للمواريث خطوة بخطوة بناءً على القواعد المذكورة في الكتاب.
- **واجهة مستخدم عصرية**: واجهة تفاعلية بسيطة تعتمد على **Streamlit** لتجربة مستخدم سلسة تشبه الدردشة.
- **دعم كامل للغة العربية**: مصمم لفهم المصطلحات الفقهية والحسابية بدقة.
- **سرعة فائقة**: مدعوم بنماذج **Llama-3** عبر منصة **Groq** لتوفير إجابات في أجزاء من الثانية.

---

##  التقنيات المستخدمة (Tech Stack)

### **Backend (خلفية النظام)**
- **Python 3.10+**: لغة البرمجة الأساسية.
- **FastAPI**: لإنشاء API سريع جداً لإدارة الطلبات.
- **LangChain**: المحرك الأساسي لعملية الـ RAG والربط بين النصوص والـ LLM.
- **Groq Cloud (Llama-3)**: أقوى النماذج اللغوية لتوليد الإجابات الشرعية.
- **HuggingFace Embeddings**: لتحويل النصوص إلى متجهات رقمية للفهم العميق.
- **ChromaDB**: قاعدة بيانات متجهة (Vector Database) لتخزين واسترجاع المعلومات بسرعة.

### **Frontend (واجهة المستخدم)**
- **Streamlit**: لإنشاء واجهة دردشة (Chatbot Interface) تفاعلية.

---

##  كيفية التشغيل والبدء

### 1. تثبيت المكتبات اللازمة
افتح التيرمينال ونفذ الأمر التالي لتثبيت كل ما يحتاجه المشروع:
`ash
pip install -r requirements.txt
`

### 2. إعداد مفاتيح الوصول
قم بإنشاء ملف باسم .env في المجلد الرئيسي وأضف فيه مفتاح API الخاص بـ Groq:
`env
GROQ_API_KEY=your_api_key_here
`

### 3. تشغيل السيرفر (FastAPI)
ابدأ بتشغيل المحرك الخلفي للمشروع:
`ash
uvicorn app.main:app --reload
`

### 4. تشغيل واجهة المستخدم (Streamlit)
في نافذة تيرمينال جديدة، قم بتشغيل الواجهة الرسومية:
`ash
streamlit run ui.py
`

---

##  هيكل المشروع
`	ext
InheritAI/
├── app/
│   ├── core/          # الإعدادات (API Keys, Config)
│   ├── services/      # منطق البحث الـ RAG
│   └── main.py        # نقطة دخول الـ FastAPI
├── data/              # الكتب والمراجع الفقهية (TXT/PDF)
├── ui.py              # واجهة المستخدم (Streamlit)
├── requirements.txt   # جميع المكتبات المطلوبة
└── .env               # المفاتيح السرية
`

---

##  إخلاء مسؤولية
هذا النظام أداة تعليمية ومساعدة للباحثين، ولا يغني عن مراجعة أهل الفتوى المختصين في القضايا الواقعية.

---
تم التطوير بواسطة **عبد الرحمن محمد حجازى** 
