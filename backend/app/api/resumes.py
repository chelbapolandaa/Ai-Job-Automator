from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.models import User, Resume
from app.models.schemas import ResumeResponse, ResumeCreate
from app.services.parser import FileParser
from app.utils.file_utils import FileManager
from app.api.auth import oauth2_scheme

router = APIRouter()
file_parser = FileParser()
file_manager = FileManager()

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

@router.post("/upload", response_model=ResumeResponse)
async def upload_resume(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Upload and parse resume file"""
    
    # Check file type
    if not file_manager.is_allowed_file(file.filename):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type not allowed. Allowed: {', '.join(['.pdf', '.docx', '.doc', '.txt'])}"
        )
    
    # Save file
    file_path = file_manager.save_upload_file(file, current_user.id)
    
    # Read and parse file
    file_content = file_manager.read_file_content(file_path)
    file_ext = file_manager.get_file_extension(file.filename)
    
    try:
        # Extract text
        raw_text = file_parser.extract_text_from_file(file_content, file_ext)
        
        # Parse with Groq
        parsed_data = await file_parser.parse_resume_with_groq(raw_text)
        
        # Save to database
        resume = Resume(
            user_id=current_user.id,
            filename=file.filename,
            file_path=file_path,
            file_type=file_ext,
            raw_text=raw_text,
            parsed_data=parsed_data
        )
        
        db.add(resume)
        db.commit()
        db.refresh(resume)
        
        return ResumeResponse(
            id=resume.id,
            user_id=resume.user_id,
            filename=resume.filename,
            file_type=resume.file_type,
            parsed_data=resume.parsed_data,
            upload_date=resume.upload_date
        )
        
    except Exception as e:
        # Clean up file on error
        file_manager.delete_file(file_path)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing resume: {str(e)}"
        )

@router.get("/", response_model=List[ResumeResponse])
def list_resumes(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List all resumes for current user"""
    
    resumes = db.query(Resume).filter(Resume.user_id == current_user.id).all()
    return resumes

@router.get("/{resume_id}", response_model=ResumeResponse)
def get_resume(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get specific resume"""
    
    resume = db.query(Resume).filter(
        Resume.id == resume_id,
        Resume.user_id == current_user.id
    ).first()
    
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )
    
    return resume

@router.delete("/{resume_id}")
def delete_resume(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete resume"""
    
    resume = db.query(Resume).filter(
        Resume.id == resume_id,
        Resume.user_id == current_user.id
    ).first()
    
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )
    
    # Delete file from storage
    if resume.file_path:
        file_manager.delete_file(resume.file_path)
    
    # Delete from database
    db.delete(resume)
    db.commit()
    
    return {"message": "Resume deleted successfully"}