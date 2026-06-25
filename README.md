# Smart Resume Screening System (AI-Powered)

## Overview

The Smart Resume Screening System is an AI-powered application that automates the initial resume evaluation process. The system compares a candidate's resume with a Job Description (JD) and generates a relevance score along with matched skills, missing skills, and a short explanation.

This project uses Natural Language Processing (NLP) techniques, specifically TF-IDF Vectorization and Cosine Similarity, to measure the similarity between a resume and a job description.

---

## Features

* Resume Parsing from PDF files
* Skill Extraction
* Job Description Matching
* Match Score Generation (0-100)
* Matched Skills Identification
* Missing Skills Detection
* Short Explanation Generation
* FastAPI REST Endpoint
* Interactive API Documentation using Swagger UI

---

## Project Structure

```text
smart_resume_screening/
│
├── app.py
├── resume_parser.py
├── matcher.py
├── requirements.txt
├── README.md
│
├── resumes/
│   └── sample_resume.pdf
│
└── data/
    └── skills.txt
```

---

## Technologies Used

* Python
* FastAPI
* Scikit-Learn
* PDFPlumber
* NumPy
* NLP
* TF-IDF Vectorization
* Cosine Similarity

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/smart-resume-screening.git

cd smart-resume-screening
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run the API

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc Documentation:

```text
http://127.0.0.1:8000/redoc
```

---

## API Endpoint

### POST /screen_resume

#### Input

* Job Description (Text)
* Resume File (PDF)

#### Output

```json
{
  "match_score": 87.32,
  "matched_skills": [
    "python",
    "sql",
    "machine learning"
  ],
  "missing_skills": [
    "fastapi"
  ],
  "explanation": "Resume matches 3 required skills and is missing 1 required skill."
}
```

---

## Approach Explanation

### Step 1: Resume Parsing

The uploaded PDF resume is parsed using PDFPlumber. The extracted text is converted into a clean format for further processing.

### Step 2: Skill Extraction

The system compares the extracted resume text against a predefined skills database and identifies the skills present in the resume.

Example:

```text
Python
SQL
Machine Learning
FastAPI
```

### Step 3: Job Description Processing

The Job Description is processed and converted into text that can be compared with the resume content.

### Step 4: TF-IDF Vectorization

The resume text and job description are transformed into numerical vectors using TF-IDF (Term Frequency - Inverse Document Frequency).

TF-IDF assigns importance to words based on:

* Frequency within the document
* Rarity across documents

This helps identify important keywords while reducing the impact of common words.

### Step 5: Cosine Similarity

Cosine Similarity is used to measure the similarity between the Job Description vector and the Resume vector.

Formula:

```text
Cosine Similarity = (A · B) / (|A| × |B|)
```

The similarity score ranges from:

```text
0 = Completely Different
1 = Identical
```

The result is multiplied by 100 to generate the final match percentage.

### Step 6: Skill Analysis

The system compares Job Description skills with Resume skills to identify:

* Matched Skills
* Missing Skills

### Step 7: Explanation Generation

A short explanation is generated summarizing:

* Match Score
* Number of Matched Skills
* Number of Missing Skills

---

## Example Workflow

```text
Job Description
        |
        v
Resume Upload
        |
        v
Resume Parsing
        |
        v
Skill Extraction
        |
        v
TF-IDF Vectorization
        |
        v
Cosine Similarity
        |
        v
Match Score Calculation
        |
        v
Matched/Missing Skills
        |
        v
JSON Response
```

---

## Future Improvements

* Sentence Transformer Embeddings
* Resume Ranking for Multiple Candidates
* ATS Score Generation
* Skill Weighting
* Experience-Based Matching
* MongoDB/PostgreSQL Integration
* Docker Deployment

---

## Author

Naveen Paswan

Python Developer | AI/ML Engineer

Email: [naveenpaswan0803@gmail.com](mailto:naveenpaswan0803@gmail.com)
