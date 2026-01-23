from utils import clean_text, calculate_similarity, extract_skills_from_jd, match_resume_skills
# ------------------Load Files------------------
with open("sample_data/resume.txt", "r", encoding="utf-8") as file:
    resume_text = file.read()

with open("sample_data/job_description.txt", "r", encoding="utf-8") as file:
    job_text = file.read()

# ------------------Clean Text------------------
resume_cleaned = clean_text(resume_text)
job_cleaned = clean_text(job_text)

# ------------------Extract Skills------------------
jd_skills = extract_skills_from_jd(job_cleaned)
matched_skills, missing_skills = match_resume_skills(resume_cleaned, jd_skills)

# ------------------Calculate Similarity------------------
match_percentage = calculate_similarity(resume_cleaned, job_cleaned)

# ------------------Output------------------
print("Resume vs Job Description Match Score:")
print(f"{match_percentage}%\n")

print("Skills found in Resume:")
print(matched_skills)

print("\nSkills required in Job Description:")
print(jd_skills)

print("\nMatched Skills:")
print(matched_skills)

print("\nMissing Skills (from JD):")
print(missing_skills)

# Skill match percentage
if len(jd_skills) > 0:
    skill_match_percentage = (len(matched_skills) / len(jd_skills)) * 100
else:
    skill_match_percentage=0

print("\nSkill Match Percentage:")
print(f"{round(skill_match_percentage, 2)} %")