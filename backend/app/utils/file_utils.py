import os
import uuid
from pathlib import Path
from typing import Optional
from fastapi import UploadFile
from app.core.config import settings

class FileManager:
    def __init__(self):
        self.upload_dir = Path(settings.UPLOAD_DIR)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
    
    def save_upload_file(self, file: UploadFile, user_id: int) -> str:
        """Save uploaded file and return file path"""
        
        # Generate unique filename
        file_ext = Path(file.filename).suffix.lower()
        unique_filename = f"{user_id}_{uuid.uuid4()}{file_ext}"
        
        # Save file
        file_path = self.upload_dir / unique_filename
        with open(file_path, "wb") as buffer:
            content = file.file.read()
            buffer.write(content)
        
        return str(file_path)
    
    def get_file_extension(self, filename: str) -> str:
        """Get file extension"""
        return Path(filename).suffix.lower()
    
    def is_allowed_file(self, filename: str) -> bool:
        """Check if file extension is allowed"""
        file_ext = self.get_file_extension(filename)
        return file_ext in settings.ALLOWED_EXTENSIONS
    
    def read_file_content(self, file_path: str) -> bytes:
        """Read file content as bytes"""
        with open(file_path, "rb") as file:
            return file.read()
    
    def delete_file(self, file_path: str) -> bool:
        """Delete file from storage"""
        try:
            path = Path(file_path)
            if path.exists():
                path.unlink()
                return True
            return False
        except Exception:
            return False