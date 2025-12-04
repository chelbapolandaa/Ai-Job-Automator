from .auth import router as auth_router
from .resumes import router as resumes_router
from .jobs import router as jobs_router
from .analyze import router as analyze_router
from .generate import router as generate_router

__all__ = ["auth_router", "resumes_router", "jobs_router", "analyze_router", "generate_router"]