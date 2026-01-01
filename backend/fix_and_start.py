import sys
import subprocess

print("🔧 Setting up AI Tutor Backend...")
print(f"Python version: {sys.version}")

# Install dependencies
packages = [
    "fastapi==0.104.1",
    "uvicorn[standard]==0.24.0", 
    "pydantic==2.5.0",
    "sqlalchemy==2.0.23",
    "passlib[bcrypt]==1.7.4",
    "python-jose[cryptography]==3.3.0",
    "python-multipart==0.0.6",
    "email-validator==2.1.0"
]

print("\n📦 Installing dependencies...")
for package in packages:
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package}")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install {package}: {e}")

print("\n🚀 Starting backend server...")
try:
    subprocess.run([sys.executable, "main.py"])
except KeyboardInterrupt:
    print("\n👋 Server stopped by user")
except Exception as e:
    print(f"❌ Error starting server: {e}")
