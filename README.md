<div align="center">

# 🤖 JobAI Automator

### **AI-Powered Resume Analysis & Job Compatibility Dashboard**

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://reactjs.org/)
[![Groq](https://img.shields.io/badge/Groq-000000?style=for-the-badge&logo=groq&logoColor=white)](https://groq.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)

*A sleek and modern web platform designed to analyze resumes, track job applications, and enhance job seeker productivity using AI.*

</div>

## 🚀 Features (Current)

### **1. Dashboard UI**
A responsive and clean dashboard containing:

- Quick overview cards (Saved Jobs, Templates, Applications, Total Items)
- Modern panel layout using a professional color palette
- Actionable interface ready for future automation modules

### **2. Template Management (Frontend Ready)**

- UI for creating and managing templates
- Designed to support resume & cover letter templates

### **3. Application Tracking (Frontend Ready)**

- prepared to track job applications
- Will include filtering, sorting, and timeline progress

### **4. Saved Jobs (Frontend Ready)**

- Placeholder system for saving and viewing job posts
- Layout ready for integration with scraping or APIs

### **5. Clean Project Structure**

- Organized frontend/ and backend/ directories
- Ready for scaling into more complex system architecture

---

## 🧩 Features (Planned / In Development)

### AI Resume Generator

Auto-generate professional resumes based on user profile and job description

### AI Cover Letter Generator

Personalized cover letters tailored to job posts

### Job Description Analyzer

Extract required skills & compare with user’s experience

### Auto-Apply Robot (Experimental)

Semi-automated job application system

### Chrome Extension (Future Roadmap)

Instantly save jobs from LinkedIn/Indeed

### Dark Mode UI

Modern aesthetic with toggle support

---

## 🛠️ **Full-Stack Tech Stack Mastery**

### **Frontend Development**
- **Framework**: React 18 with Next.js App Router
- **State Management**: Custom hooks & Context API
- **Styling**: CSS-in-JS with responsive design
- **Real-time Features**: WebSocket-ready architecture

### **Backend Engineering**  
- **API Framework**: FastAPI with automatic docs
- **Database**: PostgreSQL with custom ORM-like layer
- **Authentication**: JWT-based secure admin access
- **File Processing**: Multi-format support (PDF, TXT, DOCX)

### **AI/ML Implementation**
- **LLM Integration**: GROQ API for high-speed inference
- **Vector Search**: FAISS for efficient similarity matching
- **NLP Processing**: SentenceTransformers for embeddings
- **RAG Pipeline**: Document chunking & retrieval augmentation

---


## 🏗️ Tech Stack
- **Backend**: FastAPI, Python, Uvicorn
- **Frontend**: React, Next.js, Tailwind CSS
- **AI/ML**: GROQ API, FAISS, SentenceTransformers
- **Database**: SQLite with SQLAlchemy-like interface
- **Vector Store**: FAISS for efficient similarity search

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- GROQ API Key

### Backend Setup
```bash
# Clone repository
git clone <your-repo-url>
cd backend

# Create virtual environment
python -m venv myvenv
source myvenv/bin/activate  # Windows: myvenv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
echo "GROQ_API_KEY=your_groq_api_key_here" > .env

# Start server
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### Default Admin Credentials
Username: test@examples.com

Password: password123

---

## 📸 Screenshots
<div align="center">

### Dashboard
<img src="./screenshots/dashboard.PNG" alt="Chat Bot" width="800"/>

### API
<img src="./screenshots/API.PNG" alt="Admin Dashboard" width="800"/>

</div>

---

## 🛠️ Configuration

### Environment Variables
```bash
GROQ_API_KEY=your_groq_api_key
DATABASE_URL=sqlite:///support_bot.db
UPLOAD_DIR=uploads
```
---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments
GROQ for ultra-fast LLM inference

FAISS for efficient vector search

FastAPI for modern Python web framework

SentenceTransformers for embeddings

---

<div align="center">
Built with ❤️ for modern customer support solutions
</div>


