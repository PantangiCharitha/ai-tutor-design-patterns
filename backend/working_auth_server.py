from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
import hashlib

# Simple in-memory storage
users = {}
next_id = 1

# Models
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
    user: UserResponse

# App
app = FastAPI(title="AI Tutor Auth")

# CORS - Allow all frontend ports
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002", "http://localhost:3003"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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
    global next_id
    
    print(f"🔍 Signup attempt: {user_data.email}")
    
    # Check if user exists
    for user in users.values():
        if user["email"] == user_data.email:
            print(f"❌ Email already exists: {user_data.email}")
            raise HTTPException(status_code=400, detail="Email already registered")
        if user["username"] == user_data.username:
            print(f"❌ Username already exists: {user_data.username}")
            raise HTTPException(status_code=400, detail="Username already taken")
    
    # Validate password
    if not validate_password(user_data.password):
        print(f"❌ Password validation failed for: {user_data.email}")
        raise HTTPException(
            status_code=400, 
            detail="Password must be at least 8 characters long and contain uppercase, lowercase, and numbers"
        )
    
    # Create user
    user_id = next_id
    next_id += 1
    
    users[user_id] = {
        "id": user_id,
        "email": user_data.email,
        "username": user_data.username,
        "full_name": user_data.full_name,
        "hashed_password": hash_password(user_data.password),
        "is_active": True
    }
    
    print(f"✅ User created successfully: {user_data.email}")
    
    return UserResponse(
        id=user_id,
        email=user_data.email,
        username=user_data.username,
        full_name=user_data.full_name
    )

@app.post("/api/auth/login", response_model=Token)
def login(credentials: UserLogin):
    print(f"🔍 Login attempt: {credentials.email}")
    
    # Find user
    user = None
    for u in users.values():
        if u["email"] == credentials.email:
            user = u
            break
    
    if not user:
        print(f"❌ User not found: {credentials.email}")
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    if user["hashed_password"] != hash_password(credentials.password):
        print(f"❌ Password mismatch for: {credentials.email}")
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    # Create token
    token = f"token_{user['id']}"
    
    print(f"✅ Login successful: {credentials.email}")
    
    return Token(
        access_token=token,
        token_type="bearer",
        expires_in=1800,
        user=UserResponse(
            id=user["id"],
            email=user["email"],
            username=user["username"],
            full_name=user["full_name"]
        )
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

if __name__ == "__main__":
    print("🚀 Starting Working Auth Server...")
    print("📡 Server will run on: http://localhost:8000")
    print("🔧 CORS enabled for: localhost:3000-3003")
    print("✅ Ready for signup and signin!")
    uvicorn.run("working_auth_server:app", host="0.0.0.0", port=8000, reload=True)
