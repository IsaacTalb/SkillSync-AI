import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS = [
    "python", "java", "php", "laravel", "fastapi",
    "machine learning", "deep learning",
    "sql", "mysql", "postgresql",
    "docker", "git", "rest api"
]

def extract_skills(text):
    skills_found = []
    for skill in SKILLS:
        if skill in text:
            skills_found.append(skill)
    return list(set(skills_found))
