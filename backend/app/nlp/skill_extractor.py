SKILLS = [
    "python",
    "docker"
    "fastapi",
    "sql"
    "machine learning",
]

def extrack_skills(text):
    
    found = []
    
    for skill in SKILLS:
        if skill in text:
            found.append(skill)
            
    return found

