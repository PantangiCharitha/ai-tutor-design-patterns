import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from fastapi import FastAPI
    from fastapi.middleware.cors import CORSMiddleware
    import uvicorn
    
    print("✅ All imports successful!")
    
    app = FastAPI(title="AI Tutor Standalone Server")
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002", "http://localhost:3003"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    @app.get("/")
    def root():
        return {"message": "Backend is running!", "status": "healthy"}
    
    @app.get("/health")
    def health():
        return {"status": "healthy", "server": "standalone"}
    
    @app.post("/api/auth/signup")
    def signup():
        return {"id": 1, "email": "test@example.com", "username": "testuser"}
    
    @app.post("/api/auth/login")
    def login():
        return {
            "access_token": "standalone_token_123",
            "token_type": "bearer",
            "expires_in": 1800,
            "user": {"id": 1, "email": "test@example.com", "username": "testuser"}
        }
    
    if __name__ == "__main__":
        print("🚀 Starting Standalone Backend Server...")
        print("📡 Server will run on: http://localhost:8000")
        print("✅ No virtual environment needed!")
        print("🔄 Server will keep running...")
        print("=" * 50)
        
        # Run without reload to prevent shutdown
        uvicorn.run(app, host="0.0.0.0", port=8000, reload=False, log_level="info")

except ImportError as e:
    print(f"❌ Import error: {e}")
    print("🔧 Trying to install missing packages...")
    try:
        import subprocess
        subprocess.run([sys.executable, "-m", "pip", "install", "fastapi", "uvicorn"], check=True)
        print("✅ Packages installed! Please run this script again.")
    except:
        print("❌ Failed to install packages. Please run: pip install fastapi uvicorn")
except Exception as e:
    print(f"❌ Error: {e}")
    print("🔧 Please check your Python installation")
