from flask import Flask, render_template
from utils import extract_skills_from_jd, rank_resumes

app = Flask(__name__)

RESUME_FOLDER = "sample_data/RESUMES"
JOB_DESCRIPTION_FILE = "sample_data/job_description.txt"


@app.route("/")
def home():
    with open(JOB_DESCRIPTION_FILE, "r", encoding="utf-8") as f:
        job_text = f.read()

    jd_skills = extract_skills_from_jd(job_text)
    results = rank_resumes(RESUME_FOLDER, job_text, jd_skills)

    return render_template(
        "index.html",
        jd_skills=jd_skills,
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)
