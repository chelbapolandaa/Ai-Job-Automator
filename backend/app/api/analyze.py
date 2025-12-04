from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime  # ← TAMBAH INI
from app.core.database import get_db
from app.models.models import User, Resume, Job, Application
from app.models.schemas import AnalysisRequest, AnalysisResponse
from app.services.analyzer import ResumeAnalyzer
from app.api.auth import oauth2_scheme

router = APIRouter()
analyzer = ResumeAnalyzer()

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

@router.post("/", response_model=AnalysisResponse)
async def analyze_compatibility(
    analysis_request: AnalysisRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Analyze compatibility between resume and job"""
    
    # Get resume and job
    resume = db.query(Resume).filter(
        Resume.id == analysis_request.resume_id,
        Resume.user_id == current_user.id
    ).first()
    
    job = db.query(Job).filter(
        Job.id == analysis_request.job_id,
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
        # Analyze compatibility
        analysis_result = await analyzer.analyze_compatibility(resume_data, jd_data)
        
        # Create or update application record
        application = db.query(Application).filter(
            Application.resume_id == resume.id,
            Application.job_id == job.id
        ).first()
        
        if not application:
            application = Application(
                user_id=current_user.id,
                resume_id=resume.id,
                job_id=job.id,
                status="analyzed"
            )
        
        # Update application with analysis results
        application.ats_score = analysis_result.get("ats_score", 0)
        application.compatibility_score = analysis_result.get("compatibility_score", 0)
        application.analysis_data = analysis_result
        application.missing_skills = analysis_result.get("missing_skills", [])
        application.suggestions = analysis_result.get("suggestions", [])
        
        # Update resume last analyzed timestamp - FIXED
        resume.last_analyzed = datetime.utcnow()  # ← PERBAIKAN DI SINI
        
        db.add(application)
        db.add(resume)
        db.commit()
        
        return AnalysisResponse(
            ats_score=application.ats_score or 0,
            compatibility_score=application.compatibility_score or 0,
            missing_skills=application.missing_skills or [],
            suggestions=application.suggestions or [],
            analysis_data=application.analysis_data or {}
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Analysis failed: {str(e)}"
        )

@router.get("/applications")
def get_applications(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all applications for current user"""
    
    applications = db.query(Application).filter(
        Application.user_id == current_user.id
    ).all()
    
    return applications