import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from docx import Document

SHORTLIST_THRESHOLD = 70


# 3️⃣ Text preprocessing using NLP techniques
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def read_resume(file_path):
    if file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()

    if file_path.endswith(".docx"):
        doc = Document(file_path)
        return " ".join(p.text for p in doc.paragraphs)

    return ""


# 4–5️⃣ TF-IDF + Cosine Similarity
def calculate_similarity(resume_text, jd_text):
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([resume_text, jd_text])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    return round(similarity * 100, 2)


# 6️⃣ Skill extraction
def extract_skills_from_jd(jd_text):
    jd_text = clean_text(jd_text)
    skills = [
        "python", "java", "c", "sql", "machine learning",
        "data science", "aws", "flask", "django",
        "html", "css", "javascript", "react", "node"
    ]
    return [skill for skill in skills if skill in jd_text]


def match_skills(resume_text, jd_skills):
    resume_text = clean_text(resume_text)
    matched = [s for s in jd_skills if s in resume_text]
    missing = [s for s in jd_skills if s not in resume_text]
    return matched, missing


# 7–8️⃣ Final scoring and shortlisting
def process_resumes(upload_folder, jd_text):
    results = []
    jd_skills = extract_skills_from_jd(jd_text)

    for file_name in os.listdir(upload_folder):
        file_path = os.path.join(upload_folder, file_name)

        resume_text = read_resume(file_path)
        resume_text = clean_text(resume_text)

        similarity = calculate_similarity(resume_text, jd_text)
        matched, missing = match_skills(resume_text, jd_skills)

        skill_score = (len(matched) / len(jd_skills)) * 100 if jd_skills else 0
        final_score = round((0.6 * similarity) + (0.4 * skill_score), 2)

        results.append({
            "resume": file_name,
            "similarity": similarity,
            "skill_score": round(skill_score, 2),
            "final_score": final_score,
            "matched": matched,
            "missing": missing,
            "status": "Shortlisted" if final_score >= SHORTLIST_THRESHOLD else "Rejected"
        })

    # Sort resumes by final score
    results.sort(key=lambda x: x["final_score"], reverse=True)
    return results
