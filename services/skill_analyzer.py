import json
import os
import re

# Load skills database
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DB_PATH = os.path.join(BASE_DIR, "data", "skills_db.json")

with open(SKILLS_DB_PATH, "r") as f:
    SKILLS_DB = json.load(f)

def extract_skills(text: str) -> dict:
    """Extract skills from resume text by matching against skills database"""
    text_lower = text.lower()
    found_skills = {}

    for category, skills in SKILLS_DB.items():
        matched = []
        for skill in skills:
            # Match whole word only
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(pattern, text_lower):
                matched.append(skill)
        if matched:
            found_skills[category] = matched

    return found_skills

def get_skill_summary(found_skills: dict) -> dict:
    """Generate a summary of found skills"""
    total_skills = sum(len(skills) for skills in found_skills.values())
    categories_found = list(found_skills.keys())

    return {
        "found_skills": found_skills,
        "total_skills_found": total_skills,
        "categories_found": categories_found,
        "total_categories": len(categories_found)
    }

def analyze_skills(text: str) -> dict:
    """Main skill analysis function"""
    found_skills = extract_skills(text)
    summary = get_skill_summary(found_skills)
    return summary