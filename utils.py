import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ------------------ Text Cleaning ------------------
def clean_text(text):
    """
    Cleans text by:
    1. Lowercasing
    2. Removing special characters
    3. Removing extra spaces
    """
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# ------------------ TF-IDF Similarity ------------------
def calculate_similarity(resume_text, job_text):
    """
    Calculates TF-IDF similarity between resume and job description.
    Returns similarity as a percentage.
    """
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform([resume_text, job_text])
    similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return round(similarity_score[0][0] * 100, 2)

# ------------------ JD Skill Extraction ------------------
def extract_skills_from_jd(jd_text):
    """
    Extracts known skills from a job description text.
    """
    jd_text = clean_text(jd_text)

    jd_skill_keywords = [
        'python', 'java', 'c', 'c++', 'sql',
        'machine learning', 'deep learning',
        'data science', 'nlp', 'flask',
        'django', 'html', 'css', 'javascript',
        'react', 'node', 'express',
        'mongodb', 'mysql', 'aws', 'docker', 'git'
    ]

    found_skills = [skill for skill in jd_skill_keywords if skill in jd_text]
    return list(set(found_skills))

# ------------------ Resume vs JD Skill Match ------------------
def match_resume_skills(resume_text, jd_skills):
    """
    Matches resume against JD skills.
    Returns two lists: matched skills and missing skills.
    """
    resume_text = clean_text(resume_text)
    matched = []
    missing = []

    for skill in jd_skills:
        if skill in resume_text:
            matched.append(skill)
        else:
            missing.append(skill)

    return matched, missing
