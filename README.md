# SkillSync-AI
SkillSync AI analyzes resumes and job descriptions using NLP, calculates match scores, highlights missing skills, and suggests improvements.

## 🧠 How It Works

1. User uploads a resume (PDF)
2. Job description is provided
3. NLP extracts skills and context
4. ML models calculate similarity score
5. System highlights skill gaps and suggestions

---

## 🖥️ Backend – FastAPI (ML Engine)

![Backend API](images/backend-api.png)

The backend is built with **FastAPI** and handles:
- Resume PDF parsing
- Skill extraction using spaCy
- Job-resume matching with TF-IDF + BERT embeddings
- Resume improvement suggestions
- REST API endpoints for frontend consumption

## 🎨 Frontend – Streamlit (User Interface)

![Frontend UI](images/frontend-ui.png)

The frontend provides a simple, clean UI for:
- Uploading resume PDFs
- Pasting job descriptions
- Viewing match score
- Identifying missing skills
- Receiving resume improvement suggestions

Designed for fast prototyping and recruiter demos.

## 🔥 Features
- Resume PDF parsing
- Skill extraction
- Job matching score
- Missing skill insights
- API-based architecture

## 🧠 Tech Stack
- FastAPI
- Python
- spaCy
- Scikit-learn
- Streamlit

```bash
⚠ Requires Python 3.10–3.11 (spaCy compatibility)
```

## ▶️ Run Locally

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```
### Frontend
```bash
cd frontend
streamlit run app.py
```

## 📊 Output
- Match score (%)
- Skill gap analysis
- Resume-job comparison

## 📌 Use Case
- HR Tech
- ATS systems
- Job portals

