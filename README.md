# AI Resume Analyzer 🚀

### Production-Grade AI-Powered Resume Analysis Platform

An end-to-end AI Resume Analyzer built using FastAPI, Streamlit, NLP, Embeddings, FAISS, and open-source transformer models — designed to simulate a real-world AI recruitment intelligence system.

This project demonstrates modern AI Engineering concepts including:

* Resume Parsing
* NLP Pipelines
* ATS Scoring Systems
* Semantic Search
* Embedding Generation
* Vector Databases
* Candidate Ranking
* AI-Powered Resume Intelligence

The entire application runs completely locally using free and open-source tools — no paid APIs or cloud AI services required.

---

# ✨ Key Features

## Core Features

### Resume Processing

* Upload resumes in PDF and DOCX formats
* Automatic text extraction and parsing
* Structured resume analysis

### NLP & Information Extraction

* Skill extraction
* Education extraction
* Experience extraction
* Named Entity Recognition (NER)
* Keyword extraction

### ATS Intelligence

* ATS score calculation
* Resume-job description matching
* Missing skills identification
* Resume optimization suggestions
* Resume section scoring

### Semantic AI Matching

* Embedding-based similarity scoring
* Semantic search using vector embeddings
* Candidate ranking system
* AI-powered job-role matching

### Analytics Dashboard

* ATS score visualizations
* Skill gap analysis
* Resume insights dashboard
* Recruiter-style candidate analytics

---

# 🧠 AI & NLP Technologies Used

| Technology               | Purpose                 |
| ------------------------ | ----------------------- |
| spaCy                    | NLP + NER               |
| Sentence Transformers    | Embedding generation    |
| HuggingFace Transformers | Transformer models      |
| FAISS                    | Vector database         |
| scikit-learn             | Similarity calculations |
| NLTK                     | Text preprocessing      |
| SQLite                   | Local database          |
| FastAPI                  | Backend APIs            |
| Streamlit                | Frontend UI             |

---

# 🏗️ System Architecture

```text
User Uploads Resume
        ↓
FastAPI Backend
        ↓
PDF/DOCX Parsing Engine
        ↓
Text Cleaning Pipeline
        ↓
NLP Processing Layer
        ↓
Skill & Entity Extraction
        ↓
Embedding Generation
        ↓
FAISS Vector Storage
        ↓
Semantic Similarity Engine
        ↓
ATS Scoring Engine
        ↓
Analytics & Recommendations
        ↓
Streamlit Dashboard
```

---

# 📂 Project Structure

```text
ai_resume_analyzer/
│
├── backend/
│   └── app/
│       ├── api/
│       ├── database/
│       ├── nlp/
│       ├── services/
│       ├── utils/
│       └── main.py
│
├── frontend/
│   └── app.py
│
├── data/
├── models/
├── tests/
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

# ⚙️ Installation & Setup

## 1. Clone Repository

```bash
git clone <your-repository-url>
cd ai_resume_analyzer
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Download NLP Model

```bash
python -m spacy download en_core_web_sm
```

---

# 🚀 Running the Project

## Start FastAPI Backend

```bash
uvicorn backend.app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Start Streamlit Frontend

Open a new terminal and run:

```bash
streamlit run frontend/app.py
```

Frontend URL:

```text
http://localhost:8501
```

---

# 📊 ATS Scoring Engine

The ATS engine evaluates resumes using:

* Skill overlap analysis
* Keyword matching
* Semantic similarity
* Resume structure analysis
* Missing skill detection

### ATS Formula

```python
score = matched_skills / total_required_skills * 100
```

---

# 🔍 Semantic Similarity Engine

The project uses:

```text
all-MiniLM-L6-v2
```

from Sentence Transformers for local embedding generation.

Features:

* Semantic resume matching
* Meaning-based candidate ranking
* Embedding similarity search
* AI-driven relevance scoring

---

# 🗄️ FAISS Vector Database

FAISS enables:

* High-speed vector search
* Semantic retrieval
* Candidate ranking
* Resume similarity analysis
* Embedding storage

This is the same foundational concept used in:

* RAG systems
* AI search engines
* LLM retrieval pipelines

---

# 📈 Example Workflow

1. Upload Resume
2. Paste Job Description
3. Analyze Resume
4. View:

   * ATS Score
   * Similarity Score
   * Missing Skills
   * Resume Feedback
   * Skill Match Analytics

---

# 🧪 API Endpoints

## Upload Resume

```http
POST /upload
```

## Analyze Resume

```http
POST /analyze
```

## Get ATS Score

```http
GET /ats-score
```

---

# 🐳 Docker Support

## Build Docker Image

```bash
docker build -t ai-resume-analyzer .
```

## Run Docker Container

```bash
docker run -p 8000:8000 ai-resume-analyzer
```

---

# 🧠 Concepts Demonstrated

This project demonstrates real-world AI Engineering concepts:

* NLP Pipelines
* Transformer Embeddings
* Semantic Search
* Vector Databases
* ATS Systems
* FastAPI Backend Architecture
* Streamlit Frontend Engineering
* Dockerization
* Local AI Inference
* Production AI System Design

---

# 🔥 Future Improvements

Planned advanced features:

* OCR for scanned resumes
* Resume chatbot using RAG
* LangChain integration
* Local LLM integration
* Voice-based resume analysis
* AI interview preparation assistant
* Recruiter analytics dashboard
* Multi-candidate comparison engine

---

# 💼 Resume-Worthy Highlights

* Built a production-grade AI Resume Analyzer using FastAPI, Streamlit, NLP, and FAISS.
* Developed semantic resume-job matching using transformer embeddings.
* Designed ATS scoring and skill extraction pipelines using spaCy and scikit-learn.
* Implemented vector similarity search using FAISS for candidate retrieval and ranking.
* Engineered modular AI backend architecture using fully local open-source AI models.

---

# 📚 What I Learned

Through this project, I gained hands-on experience with:

* NLP Engineering
* Embedding Models
* Semantic Search
* AI Backend Development
* Vector Databases
* FastAPI APIs
* Streamlit Dashboards
* AI System Architecture
* Local Model Inference
* Docker Deployment

---

# 🧩 Why This Project Matters

This project goes beyond traditional CRUD applications and demonstrates practical AI Engineering skills used in modern AI-powered recruitment systems.

It showcases:

* Real AI architecture
* NLP pipelines
* Semantic AI search
* Production backend engineering
* AI-driven ranking systems

Suitable for:

* AI Engineer roles
* NLP Engineer roles
* Applied AI Engineer roles
* GenAI Engineer roles
* AI Backend Engineer roles

---

# 👨‍💻 Author

### Nimish Pathak

AI Engineering | NLP | FastAPI | Generative AI | Semantic Search | AI Systems

---


