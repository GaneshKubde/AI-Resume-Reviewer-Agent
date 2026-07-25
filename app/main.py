import streamlit as st
from PyPDF2 import PdfReader
from docx import Document

def read_pdf(file):
    reader=PdfReader(file)
    return "\n".join(page.extract_text() or "" for page in reader.pages)

def read_docx(file):
    doc=Document(file)
    return "\n".join(p.text for p in doc.paragraphs)

def extract_text(file):
    if file.name.endswith(".pdf"):
        return read_pdf(file)
    if file.name.endswith(".docx"):
        return read_docx(file)
    return file.read().decode("utf-8")

def simple_review(resume,jd):
    skills=["Python","Java","SQL","Azure","LangChain","LangGraph","Docker","Git","REST","FastAPI"]
    found=[s for s in skills if s.lower() in resume.lower()]
    missing=[s for s in skills if s.lower() not in resume.lower() and s.lower() in jd.lower()]
    score=max(0,min(100,int((len(found)/(len(found)+len(missing)+1))*100)+20))
    return score,found,missing

st.title("Resume Reviewer AI")

resume=st.file_uploader("Upload Resume",type=["pdf","docx","txt"])
jd=st.text_area("Paste Job Description")

if st.button("Review") and resume and jd:
    text=extract_text(resume)
    score,found,missing=simple_review(text,jd)
    st.metric("ATS Score",score)
    st.subheader("Detected Skills")
    st.write(found)
    st.subheader("Missing Skills")
    st.write(missing)
    st.subheader("Suggestions")
    if missing:
        st.write("• Add measurable experience for: "+", ".join(missing))
    else:
        st.success("Great match!")
