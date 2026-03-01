import streamlit as st
from matcher import extract_text_from_pdf, calculate_similarity, extract_missing_keywords

def main():
    st.set_page_config(page_title="Resume Keyword Matcher", page_icon="📄", layout="wide")
    
    # Custom CSS for a cleaner look
    st.markdown("""
        <style>
        .stButton>button {
            width: 100%;
            background-color: #4CAF50;
            color: white;
            font-weight: bold;
        }
        .stButton>button:hover {
            background-color: #45a049;
        }
        .metric-container {
            background-color: #f0f2f6;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }
        .keyword-tag {
            display: inline-block;
            background-color: #ff4b4b;
            color: white;
            padding: 5px 10px;
            border-radius: 15px;
            margin: 5px;
            font-size: 14px;
        }
        </style>
    """, unsafe_allow_html=True)
    
    st.title("📄 Automated Resume Keyword Matcher")
    st.markdown("Upload your resume and paste a job description to see how well they match and discover missing keywords.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("1. Upload Resume (PDF)")
        uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
        
    with col2:
        st.subheader("2. Paste Job Description")
        jd_text = st.text_area("Job Description Text", height=200, placeholder="Paste the full job description here...")
        
    st.markdown("---")
    
    if st.button("🔍 Analyze Match"):
        if not uploaded_file:
            st.warning("Please upload a resume PDF first.")
            return
            
        if not jd_text.strip():
            st.warning("Please paste a job description first.")
            return
            
        with st.spinner("Analyzing document..."):
            # Process PDF
            pdf_bytes = uploaded_file.read()
            resume_text = extract_text_from_pdf(pdf_bytes)
            
            if not resume_text.strip():
                st.error("Could not extract text from the uploaded PDF. Please ensure it is text-searchable and not an image-only PDF.")
                return
                
            # Calculate metrics
            match_percentage = calculate_similarity(resume_text, jd_text)
            missing_keywords = extract_missing_keywords(resume_text, jd_text, top_n=20)
            
            # Display Results
            st.header("Analysis Results")
            
            res_col1, res_col2 = st.columns([1, 2])
            
            with res_col1:
                st.markdown("<div class='metric-container'>", unsafe_allow_html=True)
                st.metric(label="Match Percentage", value=f"{match_percentage}%")
                # Custom progress bar using HTML since st.progress requires 0.0 to 1.0
                progress_html = f"""
                <div style="width: 100%; background-color: #ddd; border-radius: 5px; margin-top: 10px;">
                    <div style="width: {match_percentage}%; background-color: #4CAF50; height: 10px; border-radius: 5px;"></div>
                </div>
                """
                st.markdown(progress_html, unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
                
            with res_col2:
                st.subheader("Missing Technical Keywords")
                if not missing_keywords:
                    st.success("Great job! Your resume contains all the top keywords from this job description.")
                else:
                    st.info("Consider adding these keywords to your resume to improve your ATS score:")
                    
                    # Display keywords as styled tags
                    tags_html = ""
                    for kw in missing_keywords:
                        tags_html += f"<span class='keyword-tag'>{kw.title()}</span>"
                    st.markdown(tags_html, unsafe_allow_html=True)
                    
            # Expanding section to show extracted text for debugging
            with st.expander("Show Extracted Resume Text"):
                st.text(resume_text)

if __name__ == "__main__":
    main()
