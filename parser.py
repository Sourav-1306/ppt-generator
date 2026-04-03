import pdfplumber
import docx
import pytesseract
from PIL import Image
import pandas as pd
import re

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text

    elif file_path.endswith(".docx"):
        doc = docx.Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])

    elif file_path.endswith(".xlsx"):
        df = pd.read_excel(file_path)
        return df.to_string()

    elif file_path.endswith((".png", ".jpg", ".jpeg")):
        return pytesseract.image_to_string(Image.open(file_path))

    return ""

def parse_mcq(text):
    questions = re.split(r'Q\.\d+', text)
    data = []

    for q in questions:
        if len(q.strip()) < 10:
            continue

        options = re.findall(r'\([A-D]\).*', q)
        answer = re.findall(r'Ans[:\- ]([A-D])', q)

        data.append({
            "question": q.strip(),
            "options": options,
            "answer": answer[0] if answer else ""
        })

    return data