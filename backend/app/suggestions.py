def resume_suggestions(resume_skills, job_skills, resume_text):
    suggestions = []

    missing = set(job_skills) - set(resume_skills)
    if missing:
        suggestions.append(
            f"Consider adding these relevant skills: {', '.join(missing)}"
        )

    if len(resume_text.split()) < 250:
        suggestions.append(
            "Resume seems short. Add more details about your experience and projects."
        )

    if "project" not in resume_text:
        suggestions.append(
            "Include projects section to demonstrate hands-on experience."
        )

    if "experience" not in resume_text:
        suggestions.append(
            "Add work or internship experience for better recruiter visibility."
        )

    if not suggestions:
        suggestions.append("Your resume matches the job requirements well.")

    return suggestions
