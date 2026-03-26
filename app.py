import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables dynamically
load_dotenv(override=True)

# Import ML and NLP elements from analyzer modules
from analyzer.extractor import extract_text_from_pdf
from analyzer.scorer import calculate_match_score
from analyzer.keywords import get_keyword_gap
from analyzer.suggestions import get_suggestions

# Set Streamlit page configuration
st.set_page_config(page_title="AI Resume Analyzer & Job Scourer", page_icon="📄", layout="wide")

def main():
    st.title("📄 AI Resume Analyzer & Job Scourer")
    st.markdown("Analyze your resume against a job description, or let our AI instantly scour the internet to find active roles for you!")

    # Separate the app into two primary tabs
    main_tab1, main_tab2 = st.tabs(["📊 Resume Matcher & Grader", "🔍 AI Job Scourer"])

    # ------------------
    # TAB 1: MATCHING
    # ------------------
    with main_tab1:
        st.header("Match Your Resume to a Target Job")
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("1. Your Resume (PDF)")
            uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])

        with col2:
            st.subheader("2. Target Job Description")
            job_description = st.text_area("Paste Job Description here", height=200)

        if st.button("Analyze Resume", type="primary"):
            if not uploaded_file:
                st.error("Please upload a resume PDF.")
                return
            if not job_description.strip():
                st.error("Please paste a job description.")
                return

            with st.spinner("Analyzing your resume against the job description..."):
                try:
                    uploaded_file.seek(0)
                    resume_text = extract_text_from_pdf(uploaded_file)
                    score = calculate_match_score(resume_text, job_description)
                    keyword_data = get_keyword_gap(resume_text, job_description)
                    
                    api_key_present = bool(os.getenv("GEMINI_API_KEY"))
                    suggestions = []
                    if api_key_present:
                        try:
                            suggestions = get_suggestions(resume_text, job_description)
                        except Exception as e:
                            st.warning(f"Could not get Gemini suggestions: {str(e)}")
                    else:
                        st.warning("GEMINI_API_KEY not found in environment. AI suggestions are disabled.")

                except Exception as e:
                    st.error(f"An error occurred during analysis: {str(e)}")
                    return

            st.divider()
            st.header("Analysis Results")
            st.metric(label="Match Score", value=f"{score}%")
            
            st.subheader("Keyword Gap Analysis")
            col_present, col_missing = st.columns(2)
            with col_present:
                st.markdown("✅ **Present in Resume:**")
                if keyword_data["present"]:
                    for kw in keyword_data["present"]:
                        st.success(kw)
                else:
                    st.info("No matching keywords found.")
                    
            with col_missing:
                st.markdown("❌ **Missing from Resume:**")
                if keyword_data["missing"]:
                    for kw in keyword_data["missing"]:
                        st.error(kw)
                else:
                    st.info("Awesome! You hit all the main keywords.")

            st.subheader("💡 AI Suggestions for Improvement")
            if suggestions:
                for s in suggestions:
                    st.markdown(f"- {s}")
            elif not api_key_present:
                st.info("Add your GEMINI_API_KEY to the .env file to see customized AI-powered suggestions.")
            else:
                st.info("No suggestions available.")

    # ------------------
    # TAB 2: JOB SCOUR
    # ------------------
    with main_tab2:
        st.header("🔍 Scour The Internet For Opportunities")
        st.markdown("With Gemini's internet-search capabilities, we will scan the web for the **most relevant** opportunities currently matching your uploaded resume.")
        
        github_url = st.text_input("Your GitHub / Portfolio Link (Optional)", placeholder="https://github.com/yourusername")
        
        # 3 Sub-tabs requested by user!
        sub_tab_internships, sub_tab_jobs, sub_tab_freelance = st.tabs(["🎓 Internships", "💼 Full-Time Jobs", "🚀 Freelance"])
        
        def display_search_runner(job_type_label):
            st.write(f"Search the live web for active {job_type_label.lower()} that perfectly match your skills.")
            
            # Using unique keys since we're using similar buttons in different tabs
            if st.button(f"Scour Web for {job_type_label}", type="primary", key=f"btn_{job_type_label}"):
                if not uploaded_file:
                    st.error("⚠️ Please upload your resume PDF in the [📊 Resume Matcher] tab first so we know your skills!")
                    return
                    
                with st.spinner(f"Scouring the internet for active {job_type_label}... hold tight!"):
                    try:
                        uploaded_file.seek(0)
                        resume_text = extract_text_from_pdf(uploaded_file)
                        
                        from analyzer.searcher import find_opportunities
                        results = find_opportunities(resume_text, github_url, job_type_label)
                        
                        st.success(f"Successfully found matching {job_type_label}!")
                        st.markdown(results)
                    except Exception as e:
                        st.error(f"Failed to find opportunities: {str(e)}")

        with sub_tab_internships:
            display_search_runner("Internships and Co-Ops")
            
        with sub_tab_jobs:
            display_search_runner("Full-Time Industry Roles")
            
        with sub_tab_freelance:
            display_search_runner("Freelance and Contract Gigs")

if __name__ == "__main__":
    main()
