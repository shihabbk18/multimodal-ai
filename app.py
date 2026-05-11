import streamlit as st
from PIL import Image

from utils.image_ai import describe_image
from utils.chat_ai import ask_ai
from utils.pdf_ai import read_pdf

st.title("🧠 Multimodal AI App (Portfolio Project)")

tab1, tab2, tab3 = st.tabs(["🖼️ Image", "📄 PDF", "💬 Chat"])

# ---------------- IMAGE ----------------
with tab1:
    img = st.file_uploader("Upload Image")

    if img:
        image = Image.open(img)
        st.image(image)

        result = describe_image(image)
        st.success(result)

# ---------------- PDF ----------------
with tab2:
    pdf = st.file_uploader("Upload PDF")

    if pdf:
        text = read_pdf(pdf)
        st.write(text[:1000])

        question = st.text_input("Ask question")

        if question:
            answer = ask_ai(text + question)
            st.write(answer)

# ---------------- CHAT ----------------
with tab3:
    q = st.text_input("Chat with AI")

    if q:
        ans = ask_ai(q)
        st.write(ans)