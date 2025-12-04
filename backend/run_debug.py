# run_debug.py
import uvicorn
import logging

# Setup detailed logging
logging.basicConfig(level=logging.DEBUG)

if __name__ == "__main__":
    print("🚀 Starting with DEBUG mode...")
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="debug"
    )