SKILLS = ["python", "java", "c", "c++", "sql",
        "machine learning", "deep learning",
        "data science", "nlp",
        "html", "css", "javascript",
        "react", "node", "express",
        "mongodb", "mysql",
        "aws", "docker", "git"]

from utils import clean_text, calculate_similarity, extract_skills

# Load resume
with open("sample_data/resume.txt", "r", encoding="utf-8") as file:
    resume_text = file.read()

# Load job description
with open("sample_data/job_description.txt", "r", encoding="utf-8") as file:
    job_text = file.read()

# Clean text
resume_cleaned = clean_text(resume_text)
job_cleaned = clean_text(job_text)


# Extract skills
skills_list = [
    "python", "java", "c", "sql", "machine learning",
    "data science", "html", "css", "javascript",
    "node", "react", "mongodb"
]

resume_skills = extract_skills(resume_cleaned, skills_list)
job_skills = extract_skills(job_cleaned, skills_list)


# Calculate similarity using utils
match_percentage = calculate_similarity(resume_cleaned, job_cleaned)

print("Resume vs Job Description Match Score:")
print(match_percentage, "%")
print("\nSkills found in Resume:")
print(resume_skills)
print("\nSkills required in Job Description:")
print(job_skills)

# Skill match percentage
matched_skills = set(resume_skills).intersection(set(job_skills))

if len(job_skills) > 0:
    skill_match_percentage = (len(matched_skills) / len(job_skills)) * 100
else:
    skill_match_percentage = 0

print("\nMatched Skills:")
print(list(matched_skills))

print("\nSkill Match Percentage:")
print(round(skill_match_percentage, 2), "%")

