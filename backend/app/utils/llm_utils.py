import json
import asyncio
from typing import Dict, Any
from groq import Groq
from app.core.config import settings

class GroqClient:
    def __init__(self):
        if not settings.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is not set in environment variables")
        
        self.client = Groq(api_key=settings.GROQ_API_KEY)
        self.model = settings.GROQ_MODEL
    
    async def parse_resume(self, resume_text: str) -> Dict[str, Any]:
        """Parse resume text using Groq"""
        
        prompt = f"""Parse this resume and extract structured information. 
        Output MUST be valid JSON format only.
        
        Resume Text:
        {resume_text[:4000]}  # Limit text length
        
        Required JSON structure:
        {{
            "name": "Full Name",
            "email": "email@example.com",
            "phone": "phone number if available",
            "summary": "professional summary",
            "experiences": [
                {{
                    "title": "Job Title",
                    "company": "Company Name",
                    "start_date": "YYYY-MM",
                    "end_date": "YYYY-MM or 'Present'",
                    "responsibilities": ["bullet point 1", "bullet point 2"]
                }}
            ],
            "education": [
                {{
                    "degree": "Degree Name",
                    "institution": "School Name",
                    "graduation_year": "YYYY"
                }}
            ],
            "skills": {{
                "technical": ["skill1", "skill2"],
                "soft": ["skill1", "skill2"]
            }},
            "keywords": ["extracted keywords"],
            "total_experience_years": number
        }}
        
        Return ONLY the JSON object, no additional text."""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a resume parsing expert. Output ONLY JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=2000
        )
        
        result = response.choices[0].message.content
        # Extract JSON from response
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            # Try to find JSON in response
            import re
            json_match = re.search(r'\{.*\}', result, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            raise ValueError("Failed to parse JSON from Groq response")
    
    async def parse_job_description(self, jd_text: str) -> Dict[str, Any]:
        """Parse job description using Groq"""
        
        prompt = f"""Analyze this job description and extract key information.
        Output MUST be valid JSON format only.
        
        Job Description:
        {jd_text[:3000]}
        
        Required JSON structure:
        {{
            "job_title": "Job Title",
            "company": "Company Name",
            "required_skills": {{
                "must_have": ["skill1", "skill2"],
                "nice_to_have": ["skill3", "skill4"]
            }},
            "keywords": ["key", "words"],
            "responsibilities": ["responsibility 1", "responsibility 2"],
            "requirements": ["requirement 1", "requirement 2"],
            "experience_years": number,
            "experience_field": "field name"
        }}
        
        Return ONLY the JSON object, no additional text."""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a job description analyzer. Output ONLY JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=1500
        )
        
        result = response.choices[0].message.content
        return json.loads(result)
    
    async def analyze_compatibility(self, resume_data: Dict[str, Any], jd_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze compatibility between resume and JD"""
        
        prompt = f"""Compare this resume with the job description and provide analysis.
        
        Resume Data:
        {json.dumps(resume_data, indent=2)}
        
        Job Description Data:
        {json.dumps(jd_data, indent=2)}
        
        Analyze and provide results in this JSON format:
        {{
            "compatibility_score": 85.5,
            "strengths": ["strength 1", "strength 2"],
            "weaknesses": ["weakness 1", "weakness 2"],
            "missing_skills": ["skill1", "skill2"],
            "suggestions": ["suggestion 1", "suggestion 2"],
            "keyword_match_percentage": 75.0,
            "experience_match": "adequate/insufficient/exceeds",
            "detailed_analysis": "text analysis here"
        }}
        
        Compatibility score should be 0-100 based on:
        - Skill match (40%)
        - Experience relevance (30%)
        - Keyword coverage (20%)
        - Overall fit (10%)
        
        Return ONLY the JSON object, no additional text."""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a career compatibility analyzer. Output ONLY JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=2000
        )
        
        result = response.choices[0].message.content
        return json.loads(result)
    
    async def generate_cover_letter(
        self, 
        resume_data: Dict[str, Any], 
        jd_data: Dict[str, Any],
        tone: str = "professional",
        length: str = "medium"
    ) -> str:
        """Generate cover letter"""
        
        prompt = f"""Write a tailored cover letter for this candidate applying for this job.
        
        Candidate Info:
        Name: {resume_data.get('name', 'Candidate')}
        Experience: {len(resume_data.get('experiences', []))} positions
        Skills: {', '.join(resume_data.get('skills', {}).get('technical', [])[:10])}
        
        Job Info:
        Title: {jd_data.get('job_title', 'the position')}
        Company: {jd_data.get('company', 'the company')}
        Requirements: {', '.join(jd_data.get('required_skills', {}).get('must_have', [])[:5])}
        
        Tone: {tone}
        Length: {length}
        
        Write a compelling cover letter that:
        1. Starts with strong opening
        2. Highlights relevant experience
        3. Matches skills to job requirements
        4. Shows enthusiasm for the role
        5. Ends with call to action
        
        Format as a professional business letter."""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are an expert cover letter writer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        
        return response.choices[0].message.content
    
    async def optimize_resume(
        self, 
        resume_data: Dict[str, Any], 
        jd_data: Dict[str, Any],
        template: str = "ats-friendly"
    ) -> Dict[str, Any]:
        """Optimize resume for ATS"""
        
        prompt = f"""Optimize this resume for the job description.
        
        Original Resume:
        {json.dumps(resume_data, indent=2)}
        
        Target Job:
        {json.dumps(jd_data, indent=2)}
        
        Optimization requirements:
        - Include keywords from job description
        - Quantify achievements where possible
        - Use action verbs
        - Keep it professional
        - Template style: {template}
        
        Return optimized resume in the same JSON structure, with these additions:
        1. Add 'optimized_experiences' with improved bullet points
        2. Add 'optimized_summary'
        3. Add 'ats_keywords_added' list
        4. Keep all original data
        
        Return ONLY the JSON object, no additional text."""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a resume optimization expert. Output ONLY JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=2500
        )
        
        result = response.choices[0].message.content
        return json.loads(result)

# Global instance
groq_client = GroqClient()

# Convenience functions
async def groq_parse_resume(text: str) -> Dict[str, Any]:
    return await groq_client.parse_resume(text)

async def groq_parse_jd(text: str) -> Dict[str, Any]:
    return await groq_client.parse_job_description(text)

async def groq_analyze_compatibility(resume_data: Dict[str, Any], jd_data: Dict[str, Any]) -> Dict[str, Any]:
    return await groq_client.analyze_compatibility(resume_data, jd_data)

async def groq_generate_cover_letter(resume_data: Dict[str, Any], jd_data: Dict[str, Any], tone: str, length: str) -> str:
    return await groq_client.generate_cover_letter(resume_data, jd_data, tone, length)

async def groq_optimize_resume(resume_data: Dict[str, Any], jd_data: Dict[str, Any], template: str) -> Dict[str, Any]:
    return await groq_client.optimize_resume(resume_data, jd_data, template)