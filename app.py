import streamlit as st
from docx import Document
import PyPDF2
import re
from io import BytesIO

st.set_page_config(page_title="Resume Analyzer", layout="centered")
st.title("Intelligent Resume Analyzer")

# Upload file
uploaded_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])

# Extract text from DOCX
def extract_text_from_docx(file):
    try:
        doc = Document(file)
        text = ""
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading DOCX file: {e}")
        return ""

# Extract text from PDF
def extract_text_from_pdf(file):
    try:
        pdf_reader = PyPDF2.PdfReader(BytesIO(file.read()))
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading PDF file: {e}")
        return ""

# Find common mistakes
def find_mistakes(text):
    mistakes = []
    text_lower = text.lower()

    # Simple common mistakes
    if "@@" in text:
        mistakes.append("Email seems invalid (contains @@).")
    typo_dict = {
        "profesionaly": "professionally",
        "bachlor": "Bachelor",
        "enginner": "Engineer",
        "django": "Django",  # Check for incorrect capitalization
        "mysql": "MySQL",
        "compitition": "competition",
        "cookingg": "Cooking"
    }
    for wrong, correct in typo_dict.items():
        if re.search(r'\b' + re.escape(wrong) + r'\b', text_lower):
            mistakes.append(f"Typo: '{wrong}' should be '{correct}'.")

    return mistakes

# Extract skills
def extract_skills(text):
    skills_list = ["Python", "Java", "C++", "HTML", "CSS", "JavaScript", "ReactJS", "MySQL", "Docker", "Git", "Django"]
    found_skills = [skill for skill in skills_list if re.search(r'\b'+re.escape(skill)+r'\b', text, flags=re.IGNORECASE)]
    return found_skills

# Process uploaded file
if uploaded_file is not None:
    st.success(f"File uploaded: {uploaded_file.name}")

    # Extract text
    if uploaded_file.name.endswith(".docx"):
        resume_text = extract_text_from_docx(uploaded_file)
    elif uploaded_file.name.endswith(".pdf"):
        resume_text = extract_text_from_pdf(uploaded_file)
    else:
        st.error("Unsupported file format.")
        resume_text = ""

    if resume_text:
        # Display text
        st.subheader("Resume Text:")
        st.text_area("", resume_text, height=400)

        # Analyze mistakes
        st.subheader("Detected Mistakes:")
        mistakes = find_mistakes(resume_text)
        if mistakes:
            for m in mistakes:
                st.error(m)
        else:
            st.success("No common mistakes detected!")

        # Extract skills
        st.subheader("Skills Found:")
        skills_found = extract_skills(resume_text)
        if skills_found:
            st.write(", ".join(skills_found))
        else:
            st.write("No skills detected.")
