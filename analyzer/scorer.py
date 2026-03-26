from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match_score(resume_text: str, jd_text: str) -> float:
    """
    Calculates the TF-IDF cosine similarity score between the resume and the job description.
    Returns a score from 0.0 to 100.0.
    """
    if not resume_text.strip() or not jd_text.strip():
        return 0.0

    documents = [jd_text, resume_text]
    
    # Initialize TF-IDF Vectorizer with English stop words
    vectorizer = TfidfVectorizer(stop_words='english')
    
    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
        
        # Cosine similarity between JD (index 0) and Resume (index 1)
        sim_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
        score = sim_matrix[0][0] * 100
        
        return round(score, 2)
    except Exception as e:
        # Fallback if something goes wrong (e.g. empty document after stop words removal)
        return 0.0
