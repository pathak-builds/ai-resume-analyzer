from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(a,b):
    
    score = cosine_similarity([a],[b])
    
    return float(score[0][0])

