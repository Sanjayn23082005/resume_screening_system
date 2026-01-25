from flask import Flask, render_template, request
from utils import extract_skills_from_jd, rank_resumes
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
JOB_DESCRIPTION_FILE = "sample_data/job_description.txt"

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():
    # Load Job Description
    with open(JOB_DESCRIPTION_FILE, "r", encoding="utf-8") as f:
        job_text = f.read()

    jd_skills = extract_skills_from_jd(job_text)
    results = []

    if request.method == "POST":
        files = request.files.getlist("resumes")

        # Remove previously uploaded resumes
        for file in os.listdir(UPLOAD_FOLDER):
            os.remove(os.path.join(UPLOAD_FOLDER, file))

        # Save uploaded resumes (single or multiple)
        for file in files:
            if file and file.filename.endswith(".txt"):
                save_path = os.path.join(UPLOAD_FOLDER, file.filename)
                file.save(save_path)

        # Run screening on uploaded resumes
        if files:
            results = rank_resumes(UPLOAD_FOLDER, job_text, jd_skills)

    return render_template(
        "index.html",
        jd_skills=jd_skills,
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)
