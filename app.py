from flask import Flask, render_template, request
import os
from utils import process_resumes, extract_skills_from_jd

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    jd_skills = []
    job_description = ""

    if request.method == "POST":
        # --->Job Description from user
        job_description = request.form.get("job_description", "")

        if job_description.strip():
            jd_skills = extract_skills_from_jd(job_description)

        # ---->Upload resumes
        files = request.files.getlist("resumes")
        for file in files:
            if file.filename:
                save_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
                file.save(save_path)

        # --->Process resumes
        results = process_resumes(app.config["UPLOAD_FOLDER"], job_description)

    return render_template(
        "index.html",
        job_description=job_description,
        jd_skills=jd_skills,
        results=results
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
