from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import os

from app.core.config import settings
from app.core.database import engine, Base
from app.api import auth_router, resumes_router, jobs_router, analyze_router, generate_router
from fastapi.middleware.cors import CORSMiddleware

# Create database tables
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Starting AI Job Application Automator...")
    Base.metadata.create_all(bind=engine)
    
    # Create uploads directory if it doesn't exist
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    
    yield
    
    # Shutdown
    print("👋 Shutting down...")

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered job application optimization system",
    version=settings.APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow semua origin untuk development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Mount static files (for uploads)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

# Include routers
app.include_router(auth_router, prefix="/api/auth", tags=["authentication"])
app.include_router(resumes_router, prefix="/api/resumes", tags=["resumes"])
app.include_router(jobs_router, prefix="/api/jobs", tags=["jobs"])
app.include_router(analyze_router, prefix="/api/analyze", tags=["analysis"])
app.include_router(generate_router, prefix="/api/generate", tags=["generation"])

@app.get("/")
async def root():
    return {
        "message": "AI Job Application Automator API",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "endpoints": {
            "auth": "/api/auth",
            "resumes": "/api/resumes",
            "jobs": "/api/jobs",
            "analyze": "/api/analyze",
            "generate": "/api/generate"
        }
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy", 
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)