import os
import google.generativeai as genai

def find_opportunities(resume_text: str, github_url: str, job_type: str) -> str:
    """
    Uses Gemini to scour the internet for real, active job postings based on the user's resume.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Gemini API Key not found. Please set GEMINI_API_KEY in .env.")

    genai.configure(api_key=api_key)

    try:
        # Attempt to inject the Google Search Grounding tool to browse the live internet
        model = genai.GenerativeModel('gemini-2.5-flash', tools='google_search')
    except Exception:
        # Fallback if the preview SDK complains about tool formatting
        model = genai.GenerativeModel('gemini-2.5-flash')

    prompt = f"""
    You are an expert technical recruiter and AI job finder. 
    A candidate is actively looking for {job_type}.
    
    Candidate's Resume Text:
    {resume_text}
    """
    
    if github_url:
         prompt += f"\nCandidate's GitHub / Portfolio: {github_url}"

    prompt += f"""
    Tasks:
    1. SCOUR THE INTERNET (using your Google Search capability) for currently active, real {job_type} opportunities that strongly match the candidate's skills.
    2. Provide 3 to 5 highly relevant, high-quality open roles.
    3. Include the Company Name, Role Title, a concise 1-sentence reason why they are a great fit based on their resume, and a direct URL to apply or investigate the company's careers page.
    4. Format your response cleanly in Markdown. DO NOT hallucinate links. Ensure these are realistic prospects.
    """

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        raise RuntimeError(f"Failed to fetch opportunities from Gemini: {str(e)}\n(This might happen if Google Search grounding requires structural adjustment for your specific preview key!)")
