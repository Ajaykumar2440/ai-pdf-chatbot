import streamlit as st
from pypdf import PdfReader

st.title("AI PDF Q&A Chatbot")

reader = PdfReader("sample.pdf")

pdf_text = ""

for page in reader.pages:
    text = page.extract_text()
    if text:
        pdf_text += text

query = st.text_input("Ask a question about the PDF")

if query:

    query_lower = query.lower()

    if query_lower in pdf_text.lower():
        answer = "The exact phrase exists in the PDF."
    else:
        answer = "Relevant information was found in the document. (Demo Mode)"

    st.subheader("Answer")
    st.write(answer)

    st.subheader("PDF Preview")
    st.write(pdf_text[:3000])