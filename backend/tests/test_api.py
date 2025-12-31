import pytest
from fastapi.testclient import TestClient
from main import app

# Create test client
client = TestClient(app)

class TestAPI:
    """Test cases for API endpoints"""
    
    def test_root_endpoint(self):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        assert "message" in response.json()
        assert "AI Tutor for Software Design Patterns API is running" in response.json()["message"]
    
    def test_health_check_endpoint(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}
    
    def test_analyze_endpoint_valid_request(self):
        """Test analyze endpoint with valid request"""
        test_request = {
            "problem_statement": "I need to ensure that only one instance of a database connection manager exists in my application."
        }
        
        response = client.post("/api/analyze", json=test_request)
        assert response.status_code == 200
        
        data = response.json()
        assert "success" in data
        assert "recommendations" in data
        assert "processed_text" in data
        assert "analysis_time" in data
        
        assert data["success"] is True
        assert len(data["recommendations"]) > 0
        
        # Check structure of recommendations
        rec = data["recommendations"][0]
        assert "pattern_name" in rec
        assert "category" in rec
        assert "explanation" in rec
        assert "example_code" in rec
        assert "confidence_score" in rec
        assert "key_indicators" in rec
    
    def test_analyze_endpoint_empty_request(self):
        """Test analyze endpoint with empty problem statement"""
        test_request = {
            "problem_statement": ""
        }
        
        response = client.post("/api/analyze", json=test_request)
        assert response.status_code == 200
        
        data = response.json()
        assert data["success"] is True
        # Should return empty recommendations for empty input
        assert len(data["recommendations"]) == 0
    
    def test_analyze_endpoint_invalid_request(self):
        """Test analyze endpoint with invalid request"""
        # Missing problem_statement field
        test_request = {
            "invalid_field": "test"
        }
        
        response = client.post("/api/analyze", json=test_request)
        assert response.status_code == 422  # Validation error
    
    def test_get_patterns_endpoint(self):
        """Test get patterns endpoint"""
        response = client.get("/api/patterns")
        assert response.status_code == 200
        
        data = response.json()
        assert "patterns" in data
        assert len(data["patterns"]) > 0
        
        # Check structure of pattern data
        pattern = data["patterns"][0]
        assert "name" in pattern
        assert "category" in pattern
        assert "explanation" in pattern
    
    def test_cors_headers(self):
        """Test that CORS headers are properly set"""
        response = client.options("/api/analyze")
        assert response.status_code == 200
        
        # Check for CORS headers
        headers = response.headers
        assert "access-control-allow-origin" in headers or "Access-Control-Allow-Origin" in headers

if __name__ == "__main__":
    pytest.main([__file__])
