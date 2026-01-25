import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ------------------ Load Resumes ------------------
def load_resumes(resume_folder):
    resumes = {}
    for file in os.listdir(resume_folder):
        if file.endswith(".txt"):
            with open(os.path.join(resume_folder, file), "r", encoding="utf-8") as f:
                resumes[file] = f.read()
    return resumes


# ------------------ Text Cleaning ------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# ------------------ TF-IDF Similarity ------------------
def calculate_similarity(resume_text, job_text):
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([resume_text, job_text])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return round(score[0][0] * 100, 2)


# ------------------ JD Skill Extraction ------------------
def extract_skills_from_jd(jd_text):
    jd_text = clean_text(jd_text)

    skills = [
        "python", "java", "c", "c++", "sql",
        "machine learning", "deep learning",
        "data science", "nlp", "flask",
        "django", "html", "css", "javascript",
        "react", "node", "aws", "docker", "git"
    ]

    return [skill for skill in skills if skill in jd_text]


# ------------------ Resume Skill Matching ------------------
def match_resume_skills(resume_text, jd_skills):
    resume_text = clean_text(resume_text)
    matched = [skill for skill in jd_skills if skill in resume_text]
    missing = [skill for skill in jd_skills if skill not in resume_text]
    return matched, missing


# ------------------ Score One Resume ------------------
def score_resume(resume_text, job_text, jd_skills):
    similarity_score = calculate_similarity(resume_text, job_text)

    matched, missing = match_resume_skills(resume_text, jd_skills)

    skill_score = round((len(matched) / len(jd_skills)) * 100, 2) if jd_skills else 0

    # Final weighted score
    final_score = round((0.6 * similarity_score) + (0.4 * skill_score), 2)

    # Shortlisting decision
    status = "SHORTLISTED" if final_score >= 70 else "REJECTED"

    return {
        "similarity_score": similarity_score,
        "skill_score": skill_score,
        "final_score": final_score,
        "status": status,
        "matched_skills": matched,
        "missing_skills": missing
    }


# ------------------ Rank All Resumes ------------------
def rank_resumes(resume_folder, job_text, jd_skills):
    resumes = load_resumes(resume_folder)
    results = []

    for name, text in resumes.items():
        data = score_resume(text, job_text, jd_skills)
        data["resume"] = name
        results.append(data)

    results.sort(key=lambda x: x["final_score"], reverse=True)
    return results
