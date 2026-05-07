import streamlit as st
import requests

# إعدادات الصفحة
st.set_page_config(page_title="InheritAI - خبير المواريث", page_icon="⚖️")

st.title("InheritAI: نظام المواريث الذكي")
st.markdown("---")
st.sidebar.info("هذا النظام مدعوم بذكاء Llama-3 وكتاب 'المواريث في الشريعة الإسلامية' للشيخ الصابوني.")
if "messages" not in st.session_state:
    st.session_state.messages = []
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("اسأل عن مسألة في المواريث (مثلاً: من هم أصحاب النصف؟)"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("جاري مراجعة الكتاب والرد"):
            try:
                response = requests.get(f"http://127.0.0.1:8000/ask?question={prompt}")
                if response.status_code == 200:
                    answer = response.json().get("answer", "عذراً، لم أتمكن من العثور على إجابة.")
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    st.error("السيرفر لا يستجيب، تأكد من تشغيل FastAPI أولاً.")
            except Exception as e:
                st.error(f"حدث خطأ في الاتصال: {e}")
