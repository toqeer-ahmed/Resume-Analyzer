"""Resume parsing module using spaCy NLP."""
import spacy
from typing import Dict, List, Optional

# Try to load spaCy model, with error handling
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Warning: spaCy model 'en_core_web_sm' not found.")
    print("Please install it with: python -m spacy download en_core_web_sm")
    nlp = None

# Simple skill list
SKILL_LIST = [
    "python", "java", "c++", "html", "css", "javascript",
    "excel", "sql", "machine learning", "data analysis", "django",
    "api", "statistics", "deep learning", "react", "node"
]


def extract_skills(text: str) -> List[str]:
    """
    Extract skills from resume text.
    
    Args:
        text: Resume text to analyze
        
    Returns:
        List of unique skills found in the text
    """
    if not text:
        return []
    
    text_lower = text.lower()
    skills_found = [skill for skill in SKILL_LIST if skill in text_lower]
    return list(set(skills_found))


def parse_resume(text: str) -> Dict[str, List[str]]:
    """
    Parse resume text to extract skills and education.
    
    Args:
        text: Resume text to parse
        
    Returns:
        Dictionary with 'skills' and 'education' keys
    """
    if not text:
        return {"skills": [], "education": []}
    
    skills = extract_skills(text)
    
    # Extract simple entities using spaCy
    education = []
    if nlp is not None:
        try:
            doc = nlp(text)
            for ent in doc.ents:
                if ent.label_ in ["ORG", "EDUCATION"]:
                    education.append(ent.text)
        except Exception as e:
            print(f"Warning: Error in NLP processing: {e}")
    else:
        # Fallback: simple keyword matching for education
        education_keywords = ["university", "college", "bachelor", "master", "phd", "degree"]
        words = text.lower().split()
        for keyword in education_keywords:
            if keyword in words:
                education.append(keyword.title())

    return {
        "skills": skills,
        "education": list(set(education))
    }
