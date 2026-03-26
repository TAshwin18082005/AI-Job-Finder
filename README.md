# AI-Powered Resume Analyzer & Job Match Scorer

A Streamlit web application that compares a user's resume (PDF) against a Job Description using machine learning (TF-IDF cosine similarity) and Natural Language Processing (spaCy). It also integrates with OpenAI's GPT models to provide actionable suggestions on how to improve the resume.

## Features
- **PDF Text Extraction**: Extracts clean text from uploaded resumes using PyMuPDF.
- **Match Scoring**: Calculates a 0-100% match score based on TF-IDF cosine similarity between the resume and JD via `scikit-learn`.
- **Keyword Gap Detection**: Uses `spaCy` to extract the top 20 keywords from the job description and flags which ones are missing from your resume.
- **AI Suggestions**: Queries OpenAI's `gpt-3.5-turbo` model to provide 5 specific, actionable bullet points to improve the resume for the target job.

## How It Works
1. **Extraction**: `analyzer/extractor.py` reads the uploaded PDF bytes and extracts text page by page, stripping excess spaces.
2. **Scoring**: `analyzer/scorer.py` turns both the resume text and the job description into vector representations using `TfidfVectorizer` (with English stop words removed), then calculates their cosine similarity.
3. **Keyword Gap**: `analyzer/keywords.py` processes the target job description using spaCy NLP. It filters out stop words and extracts the most frequent nouns and proper nouns to identify key requirements, then checks if these exist in the parsed resume text.
4. **Suggestions**: `analyzer/suggestions.py` constructs a prompt with both texts and asks `gpt-3.5-turbo` for tailored improvement advice.
5. **UI**: `app.py` lays everything out using an intuitive, responsive Streamlit dashboard.

## Local Setup

### 1. Navigate to the project directory
```bash
cd resume_analyzer
```

### 2. Create and activate a Virtual Environment
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
Copy the example env file and add your OpenAI API key.
```bash
# On Windows:
copy .env.example .env

# On Mac/Linux:
cp .env.example .env
```
Edit `.env` and replace `your_key_here` with your actual OpenAI API Key.

### 5. Run the Application
```bash
streamlit run app.py
```
