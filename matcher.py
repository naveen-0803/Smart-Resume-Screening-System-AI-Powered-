from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match_score(job_description, resume_text):

    docs = [job_description, resume_text]

    vectorizer = TfidfVectorizer(stop_words='english')

    tfidf_matrix = vectorizer.fit_transform(docs)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(similarity * 100, 2)

def skill_analysis(jd_skills, resume_skills):

    matched = list(
        set(jd_skills).intersection(set(resume_skills))
    )

    missing = list(
        set(jd_skills) - set(resume_skills)
    )

    return matched, missing


def generate_explanation(score, matched, missing):

    explanation = (
        f"Resume matches {len(matched)} required skills. "
        f"Missing {len(missing)} skills. "
        f"Overall relevance score is {score}%."
    )

    return explanation