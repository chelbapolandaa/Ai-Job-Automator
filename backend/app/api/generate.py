from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.models import User, Resume, Job, Application
from app.models.schemas import CoverLetterRequest, CVOptimizeRequest
from app.services.generator import ContentGenerator
from app.api.auth import oauth2_scheme

router = APIRouter()
generator = ContentGenerator()

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """Get current user from token"""
    from app.core.security import verify_token
    
    payload = verify_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials"
        )
    
    user_id = payload.get("sub")
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    return user

@router.post("/cover-letter")
async def generate_cover_letter(
    request: CoverLetterRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate cover letter for resume and job"""
    
    # Get resume and job
    resume = db.query(Resume).filter(
        Resume.id == request.resume_id,
        Resume.user_id == current_user.id
    ).first()
    
    job = db.query(Job).filter(
        Job.id == request.job_id,
        Job.user_id == current_user.id
    ).first()
    
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )
    
    # Get parsed data
    resume_data = resume.parsed_data or {}
    jd_data = job.parsed_data or {}
    
    if not resume_data or not jd_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Resume or job description not properly parsed"
        )
    
    try:
        # Generate cover letter
        cover_letter = await generator.generate_cover_letter(
            resume_data=resume_data,
            jd_data=jd_data,
            tone=request.tone,
            length=request.length
        )
        
        # Update application with cover letter
        application = db.query(Application).filter(
            Application.resume_id == resume.id,
            Application.job_id == job.id
        ).first()
        
        if application:
            application.cover_letter = cover_letter
            db.add(application)
            db.commit()
        
        return {
            "cover_letter": cover_letter,
            "resume_id": resume.id,
            "job_id": job.id,
            "tone": request.tone
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate cover letter: {str(e)}"
        )

@router.post("/optimize-cv")
async def optimize_cv(
    request: CVOptimizeRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Optimize CV for specific job"""
    
    # Get resume and job
    resume = db.query(Resume).filter(
        Resume.id == request.resume_id,
        Resume.user_id == current_user.id
    ).first()
    
    job = db.query(Job).filter(
        Job.id == request.job_id,
        Job.user_id == current_user.id
    ).first()
    
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )
    
    # Get parsed data
    resume_data = resume.parsed_data or {}
    jd_data = job.parsed_data or {}
    
    if not resume_data or not jd_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Resume or job description not properly parsed"
        )
    
    try:
        # Optimize resume
        optimized_resume = await generator.optimize_resume(
            original_resume=resume_data,
            jd_data=jd_data,
            template=request.template
        )
        
        return {
            "original_resume_id": resume.id,
            "job_id": job.id,
            "template": request.template,
            "optimized_resume": optimized_resume,
            "changes_made": optimized_resume.get("ats_keywords_added", [])
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to optimize CV: {str(e)}"
        )