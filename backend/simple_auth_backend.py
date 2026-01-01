from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
import hashlib
import json

# In-memory storage for testing
users_db = {}
next_user_id = 1

# Pydantic models
class UserCreate(BaseModel):
    email: str
    username: str
    full_name: Optional[str] = None
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    full_name: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str
    expires_in: int

# Create FastAPI app
app = FastAPI(title="AI Tutor Auth")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3003"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple password hashing
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def validate_password(password: str) -> bool:
    if len(password) < 8:
        return False
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    return has_upper and has_lower and has_digit

@app.post("/api/auth/signup", response_model=UserResponse)
def signup(user_data: UserCreate):
    global next_user_id
    
    # Check if user exists
    for user in users_db.values():
        if user["email"] == user_data.email:
            raise HTTPException(status_code=400, detail="Email already registered")
        if user["username"] == user_data.username:
            raise HTTPException(status_code=400, detail="Username already taken")
    
    # Validate password
    if not validate_password(user_data.password):
        raise HTTPException(
            status_code=400, 
            detail="Password must be at least 8 characters long and contain uppercase, lowercase, and numbers"
        )
    
    # Create user
    user_id = next_user_id
    next_user_id += 1
    
    users_db[user_id] = {
        "id": user_id,
        "email": user_data.email,
        "username": user_data.username,
        "full_name": user_data.full_name,
        "hashed_password": hash_password(user_data.password),
        "is_active": True
    }
    
    print(f"✅ User created: {user_data.email}")
    
    return UserResponse(
        id=user_id,
        email=user_data.email,
        username=user_data.username,
        full_name=user_data.full_name
    )

@app.post("/api/auth/login", response_model=Token)
def login(credentials: UserLogin):
    # Find user
    user = None
    for u in users_db.values():
        if u["email"] == credentials.email:
            user = u
            break
    
    if not user or user["hashed_password"] != hash_password(credentials.password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    # Create simple token
    token = f"token_{user['id']}"
    
    print(f"✅ User logged in: {credentials.email}")
    
    return Token(
        access_token=token,
        token_type="bearer",
        expires_in=1800
    )

@app.get("/api/auth/me")
def get_current_user():
    return {"message": "Auth endpoint working"}

@app.get("/")
def read_root():
    return {"message": "AI Tutor Auth API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/api/patterns")
def get_patterns():
    return {"patterns": []}

@app.post("/api/analyze")
def analyze_problem(data: dict):
    return {
        "recommendations": [
            {
                "pattern_name": "Singleton",
                "category": "Creational",
                "confidence_score": 85.5,
                "explanation": "Test pattern for authentication",
                "example_code": "class Singleton:\n    _instance = None\n    def __new__(cls):\n        if cls._instance is None:\n            cls._instance = super().__new__(cls)\n        return cls._instance",
                "key_indicators": ["single instance", "global access"]
            }
        ],
        "analysis_time": "2024-01-01T10:00:00Z"
    }

if __name__ == "__main__":
    print("🚀 Starting Simple Auth Backend...")
    print("📱 Frontend should connect to: http://localhost:8000")
    uvicorn.run("simple_auth_backend:app", host="0.0.0.0", port=8000, reload=True)
