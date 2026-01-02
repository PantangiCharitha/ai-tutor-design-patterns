import http.server
import socketserver
import json
import urllib.parse
from urllib.parse import urlparse, parse_qs

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"message": "Backend is running!", "status": "healthy"}
            self.wfile.write(json.dumps(response).encode())
        elif self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"status": "healthy", "server": "basic"}
            self.wfile.write(json.dumps(response).encode())
        elif self.path == '/patterns':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {
                "patterns": [
                    {
                        "id": 1,
                        "name": "Singleton",
                        "category": "Creational",
                        "description": "Ensures a class has only one instance and provides global access to it"
                    },
                    {
                        "id": 2,
                        "name": "Factory Method",
                        "category": "Creational",
                        "description": "Creates objects without specifying the exact class"
                    },
                    {
                        "id": 3,
                        "name": "Observer",
                        "category": "Behavioral",
                        "description": "Defines a one-to-many dependency between objects"
                    }
                ]
            }
            self.wfile.write(json.dumps(response).encode())
        else:
            super().do_GET()
    
    def do_POST(self):
        if self.path == '/api/auth/signup':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {"id": 1, "email": "test@example.com", "username": "testuser"}
            self.wfile.write(json.dumps(response).encode())
            
        elif self.path == '/api/auth/login':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {
                "access_token": "basic_token_123",
                "token_type": "bearer",
                "expires_in": 1800,
                "user": {"id": 1, "email": "test@example.com", "username": "testuser"}
            }
            self.wfile.write(json.dumps(response).encode())
            
        elif self.path == '/analyze':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                data = json.loads(post_data.decode('utf-8'))
                problem_statement = data.get('problem_statement', '')
                
                # Simple pattern analysis logic
                recommendations = []
                
                if 'single' in problem_statement.lower() or 'only one' in problem_statement.lower():
                    recommendations.append({
                        "pattern_name": "Singleton",
                        "category": "Creational",
                        "confidence_score": 85.5,
                        "explanation": "Your problem suggests needing only one instance of a class",
                        "example_code": "class Singleton:\n    _instance = None\n    def __new__(cls):\n        if cls._instance is None:\n            cls._instance = super().__new__(cls)\n        return cls._instance",
                        "key_indicators": ["single instance", "global access", "only one"]
                    })
                
                if 'create' in problem_statement.lower() or 'factory' in problem_statement.lower():
                    recommendations.append({
                        "pattern_name": "Factory Method",
                        "category": "Creational",
                        "confidence_score": 78.2,
                        "explanation": "Your problem involves object creation without specifying exact classes",
                        "example_code": "class Creator:\n    def factory_method(self):\n        pass\nclass ConcreteCreator(Creator):\n    def factory_method(self):\n        return ConcreteProduct()",
                        "key_indicators": ["object creation", "factory", "without specifying class"]
                    })
                
                if 'observer' in problem_statement.lower() or 'notify' in problem_statement.lower():
                    recommendations.append({
                        "pattern_name": "Observer",
                        "category": "Behavioral",
                        "confidence_score": 82.1,
                        "explanation": "Your problem suggests a notification system between objects",
                        "example_code": "class Subject:\n    def __init__(self):\n        self._observers = []\n    def attach(self, observer):\n        self._observers.append(observer)\n    def notify(self):\n        for observer in self._observers:\n            observer.update()",
                        "key_indicators": ["notification", "observer", "update", "notify"]
                    })
                
                # Default recommendation if no specific patterns found
                if not recommendations:
                    recommendations.append({
                        "pattern_name": "Strategy",
                        "category": "Behavioral",
                        "confidence_score": 65.0,
                        "explanation": "Consider using Strategy pattern for flexible algorithm selection",
                        "example_code": "class Strategy:\n    def execute(self): pass\nclass ConcreteStrategy(Strategy):\n    def execute(self):\n        return 'Concrete implementation'",
                        "key_indicators": ["algorithm selection", "flexible", "interchangeable"]
                    })
                
                response = {
                    "recommendations": recommendations,
                    "analysis_time": "2024-01-02T10:00:00Z",
                    "problem_statement": problem_statement,
                    "patterns_found": len(recommendations)
                }
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())
                
            except Exception as e:
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                error_response = {"error": f"Analysis failed: {str(e)}"}
                self.wfile.write(json.dumps(error_response).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

if __name__ == "__main__":
    PORT = 8000
    print("🚀 Starting Basic HTTP Server...")
    print("📡 Server will run on: http://localhost:8000")
    print("✅ No external dependencies needed!")
    print("🔄 Server will keep running...")
    print("=" * 50)
    
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"✅ Server started on port {PORT}")
        print("🔄 Waiting for requests...")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped by user")
            httpd.shutdown()
