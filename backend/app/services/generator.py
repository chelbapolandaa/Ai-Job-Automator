from typing import Dict, Any
from app.utils.llm_utils import groq_generate_cover_letter, groq_optimize_resume

class ContentGenerator:
    def __init__(self):
        pass
    
    async def generate_cover_letter(
        self,
        resume_data: Dict[str, Any],
        jd_data: Dict[str, Any],
        tone: str = "professional",
        length: str = "medium"
    ) -> str:
        """Generate tailored cover letter using Groq"""
        
        return await groq_generate_cover_letter(
            resume_data=resume_data,
            jd_data=jd_data,
            tone=tone,
            length=length
        )
    
    async def optimize_resume(
        self,
        original_resume: Dict[str, Any],
        jd_data: Dict[str, Any],
        template: str = "ats-friendly"
    ) -> Dict[str, Any]:
        """Optimize resume for specific job using Groq"""
        
        return await groq_optimize_resume(
            resume_data=original_resume,
            jd_data=jd_data,
            template=template
        )