import re


STOP_WORDS = {
    "the", "a", "an", "and", "or", "to", "of", "for", "with",
    "in", "on", "at", "by", "is", "are", "be", "as", "from",
    "this", "that", "will", "your", "our", "their", "you",
    "we", "they", "it", "if", "can", "should", "have", "has",
    "had", "job", "role", "experience", "work", "looking",
    "candidate", "responsibilities", "requirements"
}


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_keywords(text):
    text = clean_text(text)

    words = text.split()

    keywords = {
        word
        for word in words
        if len(word) > 2 and word not in STOP_WORDS
    }

    return keywords


def calculate_ats_score(resume_text, job_description):
    resume_keywords = extract_keywords(resume_text)
    job_keywords = extract_keywords(job_description)

    if len(job_keywords) == 0:
        return {
            "score": 0,
            "matched_keywords": [],
            "missing_keywords": [],
            "suggestions": ["Please provide a valid job description."]
        }

    matched_keywords = sorted(resume_keywords.intersection(job_keywords))
    missing_keywords = sorted(job_keywords.difference(resume_keywords))

    score = int((len(matched_keywords) / len(job_keywords)) * 100)

    suggestions = []

    if score >= 80:
        suggestions.append("Excellent! Your resume matches the job description very well.")

    elif score >= 60:
        suggestions.append("Good match. Add a few missing skills to improve your ATS score.")

    else:
        suggestions.append("Your resume needs improvement for this job.")
        suggestions.append("Include more relevant technical skills and keywords.")
        suggestions.append("Customize your resume according to the job description.")

    if missing_keywords:
        suggestions.append("Try including the missing keywords where appropriate.")

    return {
        "score": score,
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords,
        "suggestions": suggestions
    }