# Resume Screening & Skill Matching System

This project automates resume screening by comparing resumes with job descriptions using basic **NLP techniques**.
---

## Objective

To generate a **match score** and identify **skill gaps** between a resume and a job description.

---

## Tech Stack

* Python 3.11
* Natural Language Processing (NLP)
* TF-IDF Vectorization
* Cosine Similarity
* scikit-learn
* Git & GitHub

---
## Day 1 Progress

* Project idea finalized
* GitHub repository created
* Basic project structure set up
* Sample resume and job description added

---

## Day 2 Progress

* Text cleaning using NLP
* Resume vs Job Description similarity using **TF-IDF**
* Skill extraction from resume
* Skill extraction from job description
* Skill match percentage calculation
* Working command-line output

---

## How It Works
1. Resume and Job Description are loaded from text files
2. Text is cleaned (lowercase, remove symbols, extra spaces)
3. TF-IDF converts text into numerical vectors
4. Cosine similarity calculates the match percentage
5. Skills are extracted and compared
6. Skill match percentage is calculated
---

##  How to Run the Project
Make sure the python **3.11** is installed.
```bash
py -3.11 app.py
```
---

## Sample Output

```
Resume vs Job Description Match Score:
23.3 %

Skills found in Resume:
['python', 'c', 'sql', 'data science']

Skills required in Job Description:
['python', 'c', 'sql', 'machine learning']

Matched Skills:
['python', 'c', 'sql']

Skill Match Percentage:
75 %
```

---
## Day 3 – Dynamic JD & Skill Gap Analysis

1. Dynamic skill extraction from Job Description
2. Resume skill matching with JD skills
3. Identification of:
4. Matched skills
5. Missing skills
6. Skill match percentage calculation
7. Improved structured output



## Day 4 – Flask Web Application Integration

* Converted the command-line resume screening system into a Flask web application
* Implemented backend routing using `Flask`
* Separated logic into:
  * `app.py` – Flask routes and application flow
  * `utils.py` – Resume processing, NLP, scoring, and ranking logic
* Created a web interface using HTML and Jinja2 templates
* Displayed the following results on the web UI:
  * Job required skills
  * Ranked resumes based on final score
  * TF-IDF similarity score
  * Skill match percentage
  * Matched and missing skills
* Successfully tested the application locally at:
  * `http://127.0.0.1:5000/`




## Day 5 – Automated Resume Shortlisting & Multi-Resume Upload

- Implemented **automated resume shortlisting logic**  
- Designed a **cutoff-based decision system**:
  - Final Score ≥ 70% → **SHORTLISTED**
  - Final Score < 70% → **REJECTED**
- Added **multi-resume upload functionality** through the web interface  
- Enabled screening for:
  - Single resume upload  
  - Multiple resume uploads  
- Ranked uploaded resumes based on final score  
- Displayed detailed results including:
  - Resume name  
  - Similarity score  
  - Skill match percentage  
  - Final score  
  - Shortlisting status  
  - Matched skills  
  - Missing skills  
- Ensured clean architecture and scalable design  

---

## How the System Works

1. User uploads one or more resumes via the web interface  
2. Job Description is loaded and processed  
3. Text data is cleaned using NLP techniques  
4. TF-IDF converts text into numerical vectors  
5. Cosine similarity calculates resume–JD similarity  
6. Skills are extracted and compared  
7. Final weighted score is calculated  
8. Resumes are automatically **shortlisted or rejected**  
9. Results are displayed in a structured table  


## Day 6 – Final Integration & Output Completion

- Completed the **end-to-end resume screening workflow**
- Integrated all components into a single working system:
  - Resume upload through web interface
  - Automatic job description loading
  - NLP-based text preprocessing
  - TF-IDF vectorization
  - Cosine similarity calculation
  - Skill extraction and comparison
- Implemented **final weighted score calculation**:
  - 60% TF-IDF similarity score
  - 40% skill match percentage
- Applied **automatic shortlisting logic**:
  - Final Score ≥ 70% → **Shortlisted**
  - Final Score < 70% → **Rejected**
- Displayed screening results in a **structured tabular format**
- Ranked resumes based on **final score**
- Tested the system with **multiple resumes** to ensure correctness
