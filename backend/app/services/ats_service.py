def ats_score(resume_skills, jd_skills):
    
    matched = set(resume_skills).intersection(
        set(jd_skills)
    )
    
    score = (
        len(matched) / len(jd_skills)
        
    ) * 100
    
    return round(score, 2)

