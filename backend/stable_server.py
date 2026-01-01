from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Create simple FastAPI app
app = FastAPI(title="AI Tutor Stable Server")

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002", "http://localhost:3003"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "AI Tutor Backend is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/api/auth/signup")
def test_signup():
    return {"id": 1, "email": "test@example.com", "username": "testuser"}

@app.post("/api/auth/login")
def test_login():
    return {
        "access_token": "test_token_123",
        "token_type": "bearer",
        "expires_in": 1800,
        "user": {"id": 1, "email": "test@example.com", "username": "testuser"}
    }

if __name__ == "__main__":
    print("🚀 Starting Stable Backend Server...")
    print("📡 Server running on: http://localhost:8000")
    print("✅ Ready for testing!")
    print("🔄 Server will keep running...")
    print("⚠️  Press Ctrl+C to stop the server")
    print("=" * 50)
    
    # Run without reload to prevent auto-shutdown
    uvicorn.run("stable_server:app", host="0.0.0.0", port=8000, reload=False)
