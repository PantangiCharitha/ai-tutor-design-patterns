import requests
import json

def test_signup():
    """Test signup endpoint directly"""
    url = "http://localhost:8000/api/auth/signup"
    
    # Test data
    user_data = {
        "email": "test@example.com",
        "username": "testuser123",
        "full_name": "Test User",
        "password": "TestPass123"
    }
    
    try:
        response = requests.post(url, json=user_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 201:
            print("✅ Signup successful!")
        else:
            print("❌ Signup failed")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_signup()
