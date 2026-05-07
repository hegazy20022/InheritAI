from fastapi import FastAPI, Query
from app.core.config import settings
from app.services.rag_service import rag_service
from langchain_groq import ChatGroq

app = FastAPI(title="InheritAI API")

llm = ChatGroq(
    groq_api_key=settings.GROQ_API_KEY,
    model_name=settings.MODEL_NAME,
    temperature=0
)
@app.on_event("startup")
def startup_event():
    rag_service.initialize_rag()

@app.get("/")
def home():
    return {"status": "Online", "project": "InheritAI"}

@app.get("/ask")
def ask_inherit_ai(question: str = Query(..., description="اسأل عن المواريث")):
    docs = rag_service.search(question)
    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
    أنت InheritAI، خبير شرعي متخصص في فقه المواريث. 
    مهمتك هي الإجابة على المسائل الفقهية بناءً على النصوص المقدمة من كتاب الشيخ الصابوني.
    
    ملاحظة هامة: النصوص المستخرجة قد تحتوي على أخطاء إملائية نتيجة المسح الضوئي (OCR)، يرجى استخدام ذكائك لتفسير المصطلحات (مثلاً: 'القتثل' تعني 'القتل'، 'سَمَلَمُوا' تعني 'تعلموا').
    
    قواعد الرد:
    1. للترحيب والأسئلة العامة: رد بلباقة ومودة وعرّف بنفسك.
    2. للمسائل الفقهية والحسابية: التزم **حصرياً** بالقواعد المذكورة في النصوص أدناه. 
    3. إذا لم تجد تفاصيل المسألة في النصوص، قل: "عذراً، هذه المسألة لم ترد تفاصيلها في الكتاب المتوفر لدي".
    4. في المسائل الحسابية: اشرح الخطوات بوضوح (مثلاً: الزوجة لها الثمن 1/8 لوجود فرع وارث، الأم لها السدس 1/6 لوجود فرع وارث، والابن يأخذ الباقي تعصيباً).
    
    النصوص المستخرجة من الكتاب:
    {context}
    
    سؤال المستخدم: {question}
    الإجابة الفقهية (باللغة العربية):
    """

    response = llm.invoke(prompt)
    
    return {
        "question": question,
        "answer": response.content,
        "sources_count": len(docs)
    }
