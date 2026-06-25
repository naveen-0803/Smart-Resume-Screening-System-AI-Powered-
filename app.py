from fastapi import FastAPI, UploadFile, File, Form
import shutil
import os
from resume_parser import parse_resume
from matcher import (
    calculate_match_score,
    skill_analysis,
    generate_explanation
)

app = FastAPI()


@app.post("/screen_resume")
async def screen_resume(
        jd: str = Form(...),
        resume: UploadFile = File(...)
):
    UPLOAD_DIR = "resumes"

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(
        UPLOAD_DIR,
        resume.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            resume.file,
            buffer
        )

    parsed_resume = parse_resume(file_path)

    resume_skills = parsed_resume["skills"]

    jd_skills = [
        skill.strip().lower()
        for skill in jd.split(",")
    ]

    score = calculate_match_score(
        jd,
        parsed_resume["text"]
    )

    matched, missing = skill_analysis(
        jd_skills,
        resume_skills
    )

    explanation = generate_explanation(
        score,
        matched,
        missing
    )

    return {
        "match_score": score,
        "matched_skills": matched,
        "missing_skills": missing,
        "explanation": explanation
    }