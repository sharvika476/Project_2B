# resume_analyzer.py

import pdfplumber
import spacy
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load models once
nlp = spacy.load("en_core_web_sm")
st_model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_text_from_pdf(pdf_file):
    """
    Extract all text from a PDF file.
    """
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def extract_entities(text):
    """
    Extract named entities and potential skills from text.
    """
    doc = nlp(text)
    entities = {
        'PERSON': [],
        'ORG': [],
        'GPE': [],
        'SKILL': []
    }

    for ent in doc.ents:
        if ent.label_ in entities:
            entities[ent.label_].append(ent.text)

    # Remove duplicates
    for key in entities:
        entities[key] = list(set(entities[key]))

    return entities

def compute_similarity(resume_text, job_description):
    """
    Compute cosine similarity between resume and job description.
    """
    resume_embedding = st_model.encode([resume_text])
    job_embedding = st_model.encode([job_description])
    similarity_score = cosine_similarity(resume_embedding, job_embedding)[0][0]
    return similarity_score
