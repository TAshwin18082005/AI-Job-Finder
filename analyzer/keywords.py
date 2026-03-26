import spacy
from collections import Counter
import subprocess
import sys

# Ensure the spaCy model is loaded or downloaded if missing
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm")

def extract_keywords(text: str, top_n: int = 20) -> list[str]:
    """
    Extracts the top keywords from a given text using spaCy.
    Focuses on NOUN and PROPN, filters out stop words and short words.
    """
    doc = nlp(text.lower())
    
    words = []
    for token in doc:
        if token.is_stop or token.is_punct or len(token.text) < 2:
            continue
        # We target specific parts of speech to extract meaningful keywords
        if token.pos_ in ["NOUN", "PROPN"]:
            words.append(token.text)
            
    # Count frequencies and get the most common
    freq = Counter(words)
    return [word for word, count in freq.most_common(top_n)]

def get_keyword_gap(resume_text: str, jd_text: str) -> dict:
    """
    Extracts top 20 keywords from JD and checks their presence in the resume.
    Returns a dict with 'present' and 'missing' keyword lists.
    """
    jd_keywords = extract_keywords(jd_text, top_n=20)
    
    resume_lower = resume_text.lower()
    
    present = []
    missing = []
    
    for kw in jd_keywords:
        # Simple substring matching
        if kw in resume_lower:
            present.append(kw)
        else:
            missing.append(kw)
            
    return {"present": present, "missing": missing}
