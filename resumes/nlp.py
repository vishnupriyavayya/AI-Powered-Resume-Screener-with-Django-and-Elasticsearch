import spacy

nlp = spacy.load("en_core_web_sm")

COMMON_SKILLS = [
    "python", "django", "machine learning", "deep learning",
    "pytorch", "tensorflow", "sql", "java", "c++",
    "nlp", "computer vision", "data analysis"
]


def extract_skills(text):
    """
    Simple skill matcher using spaCy + keyword filtering.
    """
    doc = nlp(text.lower())
    found_skills = set()

    for token in doc:
        if token.text in COMMON_SKILLS:
            found_skills.add(token.text)

    return list(found_skills)
