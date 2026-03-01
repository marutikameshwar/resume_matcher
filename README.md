# Automated Resume Keyword Matcher

A professional Stremlit application that evaluates the match between a candidate's resume (PDF) and a given Job Description (Text) using TF-IDF and Cosine Similarity. The app also extracts and highlights top technical keywords from the Job Description that are missing from the uploaded Resume, providing actionable feedback to improve ATS ranking.

## Features
- **PDF Parsing**: Automatically extracts text from uploaded PDF resumes using `PyMuPDF`.
- **Match Percentage**: Calculates a quantifiable match score using **Cosine Similarity**.
- **Missing Keywords**: Identifies missing technical terms from the Resume that are prominent in the Job Description using **TF-IDF**.
- **Aesthetic UI**: A clean, responsive Streamlit interface with intuitive user feedback.

## Setup Instructions

Follow these steps to run the application locally.

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd "d:\Github_repositories\resume nlp"
   ```

2. **Create a Python Virtual Environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate the Virtual Environment**:
   - On **Windows**:
     ```powershell
     .\.venv\Scripts\activate
     ```
   - On **macOS/Linux**:
     ```bash
     source .venv/bin/activate
     ```

4. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Application**:
   ```bash
   streamlit run app.py
   ```
   *The app will automatically open in your default web browser at `http://localhost:8501`.*

## Mathematical Background

This application uses Natural Language Processing (NLP) techniques, specifically **TF-IDF** (Term Frequency-Inverse Document Frequency) and **Cosine Similarity**, to determine the match between a Resume and a Job Description.

### 1. TF-IDF Representation
Before comparing the texts, they are converted into numerical vectors. TF-IDF measures the importance of a word in a document relative to a corpus.
- **Term Frequency (TF)**: How often a word appears in the document.
- **Inverse Document Frequency (IDF)**: How common or rare the word is across all documents. Rare words (like specific technical skills) get a higher weight, while common words (like "the", "and") get a lower weight or are removed as stop words.

### 2. Cosine Similarity
Once the Resume and Job Description are converted into separate TF-IDF vectors (let's call them vectors $A$ and $B$), we calculate the **Cosine Similarity** to find the match percentage.

Cosine similarity measures the cosine of the angle $\theta$ between two non-zero vectors in a multi-dimensional space. It is calculated with the dot product of the two vectors divided by the product of their magnitudes (lengths):

$$ \text{Cosine Similarity} = \cos(\theta) = \frac{A \cdot B}{\|A\| \|B\|} $$

- If the documents are identical, the angle between their vectors is 0 degrees, and $\cos(0) = 1$ (100% match).
- If they share no common words, the angle is 90 degrees, and $\cos(90) = 0$ (0% match).

By using cosine similarity, the metric evaluated is the orientation (the context and vocabulary usage) rather than the absolute length of the documents, making it highly effective for comparing a short resume with a potentially long job description.
