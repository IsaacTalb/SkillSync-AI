from fastapi import APIRouter, UploadFile, File, Form
from app.resume_parser import extract_text_from_pdf
from app.skill_extractor import extract_skills
from app.job_matcher import match_resume_job
from app.bert_matcher import bert_match
from app.suggestions import resume_suggestions

router = APIRouter()


@router.post("/match")
async def match_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    resume_text = extract_text_from_pdf(resume)
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)
    tfidf_score = match_resume_job(resume_text, job_description)
    bert_score = bert_match(resume_text, job_description)

    final_score = (tfidf_score * 0.4) + (bert_score * 0.6)

    suggestions = resume_suggestions(
        resume_skills, job_skills, resume_text
    )

    missing_skills = list(set(job_skills) - set(resume_skills))

    return {
        "match_score": f"{round(final_score * 100, 2)}%",
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }

