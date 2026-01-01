# Minimal test to check syntax
print("Testing imports...")

try:
    from fastapi import FastAPI
    print("✅ FastAPI import OK")
except Exception as e:
    print(f"❌ FastAPI import failed: {e}")

try:
    from pydantic import BaseModel
    print("✅ Pydantic import OK")
except Exception as e:
    print(f"❌ Pydantic import failed: {e}")

try:
    from sqlalchemy import create_engine
    print("✅ SQLAlchemy import OK")
except Exception as e:
    print(f"❌ SQLAlchemy import failed: {e}")

try:
    from app.routers.auth import router
    print("✅ Auth router import OK")
except Exception as e:
    print(f"❌ Auth router import failed: {e}")

print("Import test complete")
