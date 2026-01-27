# Resume Screening & Skill Matching System

This project is a simple resume screening web application that compares uploaded resumes with a job description entered by the user and automatically shortlists candidates.

It was built as part of a **7-Day Hackathon / Placement Project** to demonstrate practical usage of basic NLP concepts using Python and Flask.

---

## What This Project Does

- Accepts a **job description directly from the user**
- Allows uploading **single or multiple resumes**
- Compares resumes against the job description
- Calculates:
  - Resume–JD similarity score
  - Skill match percentage
  - Final screening score
- Automatically **shortlists or rejects** resumes
- Displays results in a clean tabular format

---

## Tech Stack

- Python 3.11
- Flask
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Cosine Similarity
- HTML (Jinja2 Templates)
- Git & GitHub

---

## How the System Works

1. User enters a **Job Description**
2. User uploads one or more resume files (`.txt` or `.docx`)
3. Text data is cleaned (lowercase, symbols removed)
4. TF-IDF converts text into numerical vectors
5. Cosine similarity compares resumes with the job description
6. Skills are extracted from both resume and JD
7. Final score is calculated
8. Resume is marked as:
   - **Shortlisted** (Final Score ≥ 70%)
   - **Rejected** (Final Score < 70%)

---

## Scoring Logic

- Similarity Score → TF-IDF + cosine similarity  
- Skill Match Score → matched skills percentage  

```
Final Score = (Similarity % + Skill Match %) / 2
```

---

## Project Structure

```
resume_screening_system/
│
├── app.py           # Flask application
├── utils.py         # NLP & scoring logic
├── templates/
│   └── index.html   # Web interface
├── uploads/         # Uploaded resumes
├── .gitignore
├── README.md
```

---

## How to Run the Project

1. Install required libraries:
```bash
pip install flask scikit-learn python-docx
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and visit:
```
http://127.0.0.1:5000/
```

---

## Day 7 Update – User Entered Job Description

- Removed the fixed/default job description
- Added an input field so users can enter any job description manually
- Resume screening now works dynamically for different roles
- Made the system closer to a real-world recruiter tool

---

## Output

After submitting the job description and resumes, the system displays:

- Resume name
- Resume–JD similarity score
- Skill match percentage
- Final score
- Shortlisting status (**Shortlisted / Rejected**)
- Matched skills
- Missing skills

