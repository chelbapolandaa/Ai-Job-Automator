from typing import Dict, Any
from app.utils.llm_utils import groq_analyze_compatibility

class ResumeAnalyzer:
    def __init__(self):
        pass
    
    async def analyze_compatibility(
        self, 
        resume_data: Dict[str, Any], 
        jd_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze compatibility between resume and JD using Groq"""
        
        # Use Groq for comprehensive analysis
        analysis_result = await groq_analyze_compatibility(resume_data, jd_data)
        
        # Calculate ATS score (simplified)
        ats_score = self._calculate_ats_score(resume_data, jd_data)
        
        # Update result with ATS score
        analysis_result["ats_score"] = ats_score
        
        return analysis_result
    
    def _calculate_ats_score(
        self, 
        resume_data: Dict[str, Any], 
        jd_data: Dict[str, Any]
    ) -> float:
        """Calculate ATS compatibility score"""
        
        score = 0.0
        
        # 1. Keyword matching (40%)
        resume_keywords = set(resume_data.get("keywords", []))
        jd_keywords = set(jd_data.get("keywords", []))
        
        if jd_keywords:
            keyword_match = len(resume_keywords.intersection(jd_keywords)) / len(jd_keywords)
            score += keyword_match * 40
        
        # 2. Skill matching (30%)
        resume_skills = set(resume_data.get("skills", {}).get("technical", []))
        jd_required = set(jd_data.get("required_skills", {}).get("must_have", []))
        
        if jd_required:
            skill_match = len(resume_skills.intersection(jd_required)) / len(jd_required)
            score += skill_match * 30
        
        # 3. Experience matching (20%)
        resume_exp = resume_data.get("total_experience_years", 0)
        jd_exp = jd_data.get("experience_years", 0)
        
        if jd_exp > 0:
            if resume_exp >= jd_exp:
                exp_match = 1.0
            else:
                exp_match = resume_exp / jd_exp
            score += exp_match * 20
        
        # 4. Format bonus (10%)
        # Check for proper sections
        required_sections = ["experiences", "education", "skills"]
        has_sections = all(section in resume_data for section in required_sections)
        
        if has_sections:
            score += 10
        
        return min(score, 100.0)