from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Backend is running!"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/api/auth/signup")
def signup():
    return {"id": 1, "email": "test@example.com", "username": "testuser"}

@app.post("/api/auth/login")
def login():
    return {
        "access_token": "test_token",
        "token_type": "bearer", 
        "expires_in": 1800,
        "user": {"id": 1, "email": "test@example.com", "username": "testuser"}
    }

if __name__ == "__main__":
    print("🚀 Server starting...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
