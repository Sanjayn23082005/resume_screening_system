import re
#text cleaning 
def clean_text(text):
    """
    Cleans the input text by:
    1) Lowercasing
    2) Removing special characters
    3) Removing extra spaces
    """
    text=text.lower()
    text=re.sub(r'[^a-z\s]', '', text)
    text=re.sub(r'\s+', ' ', text).strip()
    return text

#TF-IDF Vectorization
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume_text, job_text):
    
    #Calculates similarity between resume and job description using TF-IDF
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform([resume_text, job_text])
    similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return round(similarity_score[0][0] * 100, 2)


# Skill Extraction
def extract_skills(text, skills_list):
    found_skills=[]
    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)
    return found_skills 