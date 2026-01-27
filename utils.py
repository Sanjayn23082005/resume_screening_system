import os
import re
import docx
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILLS_DB = [
    "python", "java", "c", "c++", "sql", "html", "css", "javascript",
    "flask", "django", "react", "node", "aws", "docker", "git",
    "machine learning", "data science", "nlp"
]

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return text

def read_resume(file_path):
    if file_path.endswith(".txt"):
        with open(file_path, "r", errors="ignore") as f:
            return f.read()

    elif file_path.endswith(".docx"):
        doc = docx.Document(file_path)
        return " ".join([para.text for para in doc.paragraphs])

    return ""


def extract_skills_from_jd(jd_text):
    jd_text = clean_text(jd_text)
    found_skills = [skill for skill in SKILLS_DB if skill in jd_text]
    return list(set(found_skills))


def extract_skills_from_resume(resume_text):
    resume_text = clean_text(resume_text)
    found_skills = [skill for skill in SKILLS_DB if skill in resume_text]
    return list(set(found_skills))

# --->main processing function
def process_resumes(resume_folder, jd_text):
    resumes = []
    resume_names = []

    for file in os.listdir(resume_folder):
        path = os.path.join(resume_folder, file)
        text = read_resume(path)
        if text.strip():
            resumes.append(clean_text(text))
            resume_names.append(file)

    if not resumes:
        return []

    # ---->TF-IDF Similarity
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([clean_text(jd_text)] + resumes)
    similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

    jd_skills = extract_skills_from_jd(jd_text)

    results = []
    for i, score in enumerate(similarity_scores):
        resume_skills = extract_skills_from_resume(resumes[i])
        matched = list(set(jd_skills) & set(resume_skills))
        missing = list(set(jd_skills) - set(resume_skills))

        skill_score = (len(matched) / len(jd_skills)) * 100 if jd_skills else 0
        similarity_percent = score * 100
        final_score = round((similarity_percent + skill_score) / 2, 2)

        status = "Shortlisted" if final_score >= 70 else "Rejected"

        results.append({
            "resume": resume_names[i],
            "similarity": round(similarity_percent, 2),
            "skill_score": round(skill_score, 2),
            "final_score": final_score,
            "matched": matched,
            "missing": missing,
            "status": status
        })

    return results 