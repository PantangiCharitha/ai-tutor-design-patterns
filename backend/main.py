from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import analyze, auth
import uvicorn

# Create FastAPI app instance
app = FastAPI(
    title="AI Tutor for Software Design Patterns",
    description="An API that analyzes problem statements and recommends software design patterns",
    version="1.0.0"
)

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # React frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(analyze.router, prefix="/api", tags=["analysis"])
app.include_router(auth.router, prefix="/api", tags=["authentication"])

@app.get("/")
def read_root():
    """Root endpoint to check if API is running"""
    return {"message": "AI Tutor for Software Design Patterns API is running"}

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
