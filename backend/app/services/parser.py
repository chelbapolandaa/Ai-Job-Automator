import io
import re
from typing import Dict, Any
from PyPDF2 import PdfReader
from docx import Document
from app.utils.llm_utils import groq_parse_resume, groq_parse_jd

class FileParser:
    @staticmethod
    def extract_text_from_file(file_content: bytes, file_type: str) -> str:
        """Extract text from PDF or DOCX file"""
        text = ""
        
        try:
            if file_type == ".pdf":
                pdf_reader = PdfReader(io.BytesIO(file_content))
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                    
            elif file_type in [".docx", ".doc"]:
                doc = Document(io.BytesIO(file_content))
                for paragraph in doc.paragraphs:
                    text += paragraph.text + "\n"
                    
            elif file_type == ".txt":
                text = file_content.decode('utf-8', errors='ignore')
                
        except Exception as e:
            raise Exception(f"Error extracting text from file: {str(e)}")
        
        # Clean text
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'\n+', '\n', text)
        
        return text.strip()
    
    @staticmethod
    async def parse_resume_with_groq(resume_text: str) -> Dict[str, Any]:
        """Parse resume text using Groq AI"""
        return await groq_parse_resume(resume_text)
    
    @staticmethod
    async def parse_jd_with_groq(jd_text: str) -> Dict[str, Any]:
        """Parse job description using Groq AI"""
        return await groq_parse_jd(jd_text)