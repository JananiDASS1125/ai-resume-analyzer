# 🤖 AI Resume Analyzer

An AI-powered resume analysis tool that extracts skills, matches resumes to job descriptions using semantic embeddings, and generates smart improvement suggestions using a RAG-based LLM pipeline.

Built with **FastAPI**, **spaCy**, **HuggingFace Transformers**, and **Sentence Transformers**.

---

## 🎯 Project Overview

Traditional resume screening is keyword-based and misses semantic meaning. This project solves that by using:
- **NLP** to extract and understand skills
- **Embeddings** to semantically match resumes with job descriptions
- **LLM (Mistral-7B)** to generate personalized improvement suggestions

---

## ✨ Features

- 📄 **Text Extraction** — Supports PDF and DOCX resume formats
- 🔍 **Skill Analysis** — Automatically categorizes skills into Programming, Web Dev, Databases, Cloud, AI/ML, and Tools
- 🎯 **Semantic Job Matching** — Uses HuggingFace embeddings and cosine similarity to score resume-job fit
- 💡 **Smart Suggestions** — RAG-based pipeline generates actionable career improvement tips
- 📊 **REST API** — Clean, documented FastAPI endpoints with Swagger UI

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| API Framework | FastAPI + Uvicorn |
| PDF Extraction | PyMuPDF, pdfplumber |
| DOCX Extraction | python-docx |
| NLP Processing | spaCy (en_core_web_sm) |
| Embeddings | HuggingFace sentence-transformers (all-MiniLM-L6-v2) |
| Similarity Matching | scikit-learn cosine similarity |
| LLM Suggestions | Mistral-7B-Instruct (HuggingFace Inference API) |
| Data Validation | Pydantic |

---

## 📁 Project Structure
ai-resume-analyzer/
├── main.py                  # FastAPI app entry point
├── requirements.txt         # Project dependencies
├── .env                     # Environment variables (HF_TOKEN)
├── README.md
├── data/
│   └── skills_db.json       # Skills knowledge base (7 categories)
├── routers/
│   ├── init.py
│   └── resume.py            # API route definitions
├── services/
│   ├── init.py
│   ├── extractor.py         # PDF/DOCX text extraction
│   ├── preprocessor.py      # NLP preprocessing pipeline
│   ├── skill_analyzer.py    # Skill extraction and categorization
│   ├── matcher.py           # Embedding-based job matching
│   └── rag.py               # RAG suggestion pipeline
└── models/
├── init.py
└── schemas.py           # Pydantic response models

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- HuggingFace account + API token

### 1. Clone the repository
```bash
git clone https://github.com/JananiDASS1125/ai-resume-analyzer.git
cd ai-resume-analyzer
```

### 2. Install dependencies
```bash
python -m pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 3. Set up environment variables
Create a `.env` file in the root folder:

HF_TOKEN=your_huggingface_token_here
Get your free token at: https://huggingface.co/settings/tokens

### 4. Run the server
```bash
uvicorn main:app --reload
```

### 5. Open Swagger UI

http://127.0.0.1:8000/docs

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/resume/extract` | Extract raw text from resume |
| POST | `/resume/analyze` | Extract and categorize skills |
| POST | `/resume/match` | Match resume to job description |
| POST | `/resume/suggest` | Generate AI improvement suggestions |

---

## 📊 Example Responses

### `/resume/analyze`
```json
{
  "filename": "resume.pdf",
  "found_skills": {
    "programming_languages": ["python", "java", "javascript"],
    "web_development": ["html", "css", "react", "react.js"],
    "databases": ["mongodb", "sql"],
    "cloud_devops": ["aws", "git", "github"],
    "tools": ["vs code", "postman", "figma"]
  },
  "total_skills_found": 15,
  "categories_found": ["programming_languages", "web_development", "databases", "cloud_devops", "tools"],
  "total_categories": 5,
  "status": "success"
}
```

### `/resume/match`
```json
{
  "filename": "resume.pdf",
  "match_score": 66.21,
  "matching_skills": ["python", "sql", "aws", "docker", "nlp", "pandas", "numpy"],
  "missing_skills": ["tensorflow", "pytorch", "scikit-learn", "langchain"],
  "recommendation": "Good match! Consider applying with minor improvements.",
  "status": "success"
}
```

---

## 🔄 Pipeline Architecture
User uploads Resume (PDF/DOCX)
↓
Text Extraction (PyMuPDF)
↓
NLP Preprocessing (spaCy)

Clean text
Tokenize
Remove stopwords
Lemmatize
↓
Skill Extraction
Match against skills_db.json
Categorize into 7 categories
↓
Semantic Job Matching
Convert to embeddings (all-MiniLM-L6-v2)
Cosine similarity score (0-100%)
Identify matching & missing skills
↓
RAG Suggestion Pipeline
Build context-aware prompt
Query Mistral-7B-Instruct
Return personalized suggestions

---

## 📈 Match Score Interpretation

| Score | Recommendation |
|---|---|
| 80% - 100% | Excellent match! Highly recommend applying |
| 60% - 79% | Good match! Consider applying with minor improvements |
| 40% - 59% | Moderate match. Upskill in missing areas before applying |
| 0% - 39% | Low match. Significant skill gaps need to be addressed |

---

## 🚀 Future Improvements

- [ ] Phase 5 — Evaluation metrics (Precision & Recall)
- [ ] Frontend UI using React or Streamlit
- [ ] Support for more file formats (TXT, HTML)
- [ ] Resume scoring dashboard
- [ ] Multi-language support

---

## 👤 Author

**Janani H**
- GitHub: [@JananiDASS1125](https://github.com/JananiDASS1125)
- Email: jananidass45@gmail.com
- LinkedIn: [Janani H](https://linkedin.com/in/jananih)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
