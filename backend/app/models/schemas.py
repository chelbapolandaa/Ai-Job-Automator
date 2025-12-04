from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

# User schemas
class UserBase(BaseModel):
    email: EmailStr
    username: Optional[str] = None
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

# Resume schemas
class ResumeBase(BaseModel):
    filename: str
    file_type: str

class ResumeCreate(ResumeBase):
    raw_text: Optional[str] = None
    parsed_data: Optional[Dict[str, Any]] = None

class ResumeResponse(ResumeBase):
    id: int
    user_id: int
    parsed_data: Optional[Dict[str, Any]] = None
    upload_date: datetime
    
    class Config:
        from_attributes = True

# Job schemas
class JobBase(BaseModel):
    title: str
    company: str
    jd_text: str

class JobCreate(JobBase):
    parsed_data: Optional[Dict[str, Any]] = None

class JobResponse(JobBase):
    id: int
    user_id: int
    parsed_data: Optional[Dict[str, Any]] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Analysis schemas
class AnalysisRequest(BaseModel):
    resume_id: int
    job_id: int

class AnalysisResponse(BaseModel):
    ats_score: float
    compatibility_score: float
    missing_skills: List[str]
    suggestions: List[str]
    analysis_data: Dict[str, Any]

# Generation schemas
class CoverLetterRequest(BaseModel):
    resume_id: int
    job_id: int
    tone: str = "professional"  # professional, friendly, formal, creative
    length: str = "medium"  # short, medium, long

class CVOptimizeRequest(BaseModel):
    resume_id: int
    job_id: int
    template: str = "ats-friendly"  # ats-friendly, modern, traditional