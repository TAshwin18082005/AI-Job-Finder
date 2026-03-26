import os
import google.generativeai as genai

def get_suggestions(resume_text: str, jd_text: str) -> list[str]:
    """
    Sends the resume and JD to Google Gemini to request exactly 5 bullet-point improvements.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Gemini API Key not found. Please set GEMINI_API_KEY in .env.")

    genai.configure(api_key=api_key)

    prompt = f"""
    You are an expert career coach and technical recruiter.
    I will provide a Job Description and a extracted text from a Resume.
    Analyze them and give exactly 5 highly actionable bullet-point suggestions on how to improve the resume to better match the job description.
    Focus on specific skills, keywords to add, or experiences to highlight based strictly on the differences.

    Job Description:
    {jd_text}

    Resume:
    {resume_text}

    Return exactly 5 bullet points, starting each with a dash '-'. Do not include any other conversational text.
    """

    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        
        reply = response.text.strip()
        
        # Parse into a clean list of strings
        lines = [line.strip().lstrip("-* ").strip() for line in reply.split('\n') if line.strip()]
        
        # Enforce returning a maximum of 5 distinct points
        return lines[:5]
    except Exception as e:
        raise RuntimeError(f"Failed to fetch suggestions from Gemini: {str(e)}")
