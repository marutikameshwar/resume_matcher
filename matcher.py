import fitz  # PyMuPDF
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity
import re

def extract_text_from_pdf(pdf_bytes):
    """
    Extracts text from a PDF file using PyMuPDF.
    
    Args:
        pdf_bytes (bytes): The raw bytes of the uploaded PDF file.
        
    Returns:
        str: The extracted text from the PDF.
    """
    text = ""
    try:
        # Open the PDF using the bytes
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text += page.get_text()
        doc.close()
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
    
    return text

def clean_text(text):
    """
    Basic text cleaning to remove special characters, extra whitespace,
    and explicitly remove common English stop words.
    """
    # Remove non-alphanumeric characters but keep spaces
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    # Replace multiple spaces with a single space
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Remove English stop words explicitly for cleaner NLP processing
    words = text.split()
    cleaned_words = [word for word in words if word.lower() not in ENGLISH_STOP_WORDS]
    
    return ' '.join(cleaned_words)

def calculate_similarity(resume_text, jd_text):
    """
    Calculates the Cosine Similarity between the Resume and Job Description using TF-IDF.
    
    Args:
        resume_text (str): Extracted text from the resume.
        jd_text (str): The provided job description text.
        
    Returns:
        float: The match percentage (0.0 to 100.0).
    """
    if not resume_text or not jd_text:
        return 0.0
        
    resume_cleaned = clean_text(resume_text)
    jd_cleaned = clean_text(jd_text)
    
    # Initialize TF-IDF Vectorizer
    # English stop words handle common words like "and", "the", etc.
    vectorizer = TfidfVectorizer(stop_words='english')
    
    try:
        # Fit and transform the texts
        tfidf_matrix = vectorizer.fit_transform([resume_cleaned, jd_cleaned])
        
        # Calculate cosine similarity between the two document vectors
        # tfidf_matrix[0] is resume, tfidf_matrix[1] is JD
        match_score = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])[0][0]
        
        # Convert to percentage
        match_percentage = round(match_score * 100, 2)
        return match_percentage
    except ValueError:
        # Handle cases where vocabulary is empty after removing stop words
        return 0.0

def extract_missing_keywords(resume_text, jd_text, top_n=20):
    """
    Identifies top technical terms in the Job Description that are missing from the Resume.
    
    Args:
        resume_text (str): Extracted text from the resume.
        jd_text (str): The provided job description text.
        top_n (int): Number of top keywords to consider from the JD.
        
    Returns:
        list: A list of missing keywords.
    """
    if not jd_text:
        return []

    resume_cleaned = clean_text(resume_text).lower()
    jd_cleaned = clean_text(jd_text).lower()
    
    # Extract keywords from JD using TF-IDF
    vectorizer = TfidfVectorizer(stop_words='english', max_features=top_n)
    
    try:
        vectorizer.fit([jd_cleaned])
        jd_keywords = vectorizer.get_feature_names_out()
    except ValueError:
        return []
        
    missing_keywords = []
    
    # Simple check if the keyword exists in the resume text
    # A more advanced approach might use exact word boundaries or stemming
    for keyword in jd_keywords:
        # Ensure we're matching whole words to avoid partial matches
        # (e.g., 'art' matching inside 'part')
        pattern = r'\b' + re.escape(keyword) + r'\b'
        if not re.search(pattern, resume_cleaned):
            missing_keywords.append(keyword)
            
    return missing_keywords
