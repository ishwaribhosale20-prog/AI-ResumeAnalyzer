import re


COMMON_SKILLS = {
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "javascript",
    "typescript",
    "html",
    "css",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "git",
    "github",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "gcp",
    "linux",
    "react",
    "angular",
    "vue",
    "django",
    "flask",
    "fastapi",
    "streamlit",
    "pandas",
    "numpy",
    "opencv",
    "tensorflow",
    "pytorch",
    "machine",
    "learning",
    "ai",
    "data",
    "analytics",
    "excel",
    "power",
    "bi"
}


RESUME_SECTIONS = [
    "summary",
    "objective",
    "education",
    "experience",
    "projects",
    "skills",
    "certifications",
    "internships",
    "achievements",
    "languages",
    "contact"
]


def detect_resume_sections(resume_text):
    text = resume_text.lower()

    detected_sections = []

    for section in RESUME_SECTIONS:
        if section in text:
            detected_sections.append(section.title())

    return detected_sections


def extract_skills(text):
    text = text.lower()

    words = re.findall(r"[a-zA-Z0-9+#.]+", text)

    found_skills = []

    for skill in COMMON_SKILLS:
        if skill in words:
            found_skills.append(skill.title())

    return sorted(found_skills)


def detect_email(text):
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


def detect_phone(text):
    pattern = r"(?:\+?\d{1,3}[- ]?)?(?:\d{10})"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


def count_words(text):
    words = re.findall(r"\b\w+\b", text)

    return len(words)


def calculate_length_score(text):
    total_words = count_words(text)

    if 400 <= total_words <= 900:
        return 10

    if 250 <= total_words < 400:
        return 8

    if 900 < total_words <= 1200:
        return 8

    if 150 <= total_words < 250:
        return 5

    if 1200 < total_words <= 1500:
        return 5

    return 2