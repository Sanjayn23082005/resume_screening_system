from flask import Flask, render_template, request
import os
from utils import process_resumes, extract_skills_from_jd

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
JD_FILE = os.path.join("sample_data", "job_description.txt")

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():
    results = []

    # 2️⃣ Load Job Description automatically
    with open(JD_FILE, "r", encoding="utf-8") as f:
        job_description = f.read()

    jd_skills = extract_skills_from_jd(job_description)

    # 1️⃣ Upload resumes
    if request.method == "POST":
        files = request.files.getlist("resumes")

        for file in files:
            if file.filename:
                save_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
                file.save(save_path)

        # 3–8️⃣ Process resumes
        results = process_resumes(app.config["UPLOAD_FOLDER"], job_description)

    # 9️⃣ Display results
    return render_template(
        "index.html",
        job_description=job_description,
        jd_skills=jd_skills,
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)
