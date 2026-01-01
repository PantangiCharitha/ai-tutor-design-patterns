# Test imports to identify issues
try:
    from app.models.user import UserCreate
    print("✅ UserCreate import successful")
except Exception as e:
    print(f"❌ UserCreate import failed: {e}")

try:
    from app.models.database import User
    print("✅ User model import successful")
except Exception as e:
    print(f"❌ User model import failed: {e}")

try:
    from app.routers.auth import router
    print("✅ Auth router import successful")
except Exception as e:
    print(f"❌ Auth router import failed: {e}")

try:
    from app.utils.auth import AuthUtils
    print("✅ AuthUtils import successful")
except Exception as e:
    print(f"❌ AuthUtils import failed: {e}")

print("All imports tested")
