import pdfplumber
import re

SKILLS_DB = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "tensorflow",
    "vosk",
    "Object-Oriented Programming",
    "pytorch",
    "fastapi",
    "flask",
    "docker",
    "aws",
    "java",
    "c",
    "c++",
    "pandas",
    "numpy",
    "git",
    "linux"
]


def extract_text_from_pdf(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + " "

    return text.lower()


def extract_skills(text):
    skills_found = []

    for skill in SKILLS_DB:
        if skill.lower() in text:
            skills_found.append(skill)

    return list(set(skills_found))


def parse_resume(pdf_path):
    text = extract_text_from_pdf(pdf_path)

    return {
        "text": text,
        "skills": extract_skills(text)
    }