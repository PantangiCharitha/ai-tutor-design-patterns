import http.server
import socketserver
import json

class QuickHandler(http.server.SimpleHTTPRequestHandler):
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
            response = {"status": "healthy", "server": "quick"}
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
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
                "access_token": "quick_token_123",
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
                
                recommendations = []
                
                if 'observer' in problem_statement.lower() or 'notify' in problem_statement.lower() or 'react' in problem_statement.lower():
                    recommendations.append({
                        "pattern_name": "Observer",
                        "category": "Behavioral",
                        "confidence_score": 92.1,
                        "explanation": "Your problem describes a notification system where multiple components need to react automatically to changes.",
                        "example_code": "class Subject:\n    def __init__(self):\n        self._observers = []\n    def attach(self, observer):\n        self._observers.append(observer)\n    def notify(self, data=None):\n        for observer in self._observers:\n            observer.update(data)",
                        "key_indicators": ["notification", "observer", "react", "automatically"]
                    })
                
                if not recommendations:
                    recommendations.append({
                        "pattern_name": "Singleton",
                        "category": "Creational",
                        "confidence_score": 75.0,
                        "explanation": "Consider using Singleton pattern for single instance management.",
                        "example_code": "class Singleton:\n    _instance = None\n    def __new__(cls):\n        if cls._instance is None:\n            cls._instance = super().__new__(cls)\n        return cls._instance",
                        "key_indicators": ["single instance", "global access"]
                    })
                
                response = {
                    "recommendations": recommendations,
                    "analysis_time": "2024-01-02T10:40:00Z",
                    "problem_statement": problem_statement,
                    "patterns_found": len(recommendations),
                    "success": True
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
                error_response = {"error": f"Analysis failed: {str(e)}", "success": False}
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
    PORT = 8002  # Use port 8002
    print(f"🚀 Starting QUICK Server on port {PORT}...")
    print("📡 Server will run on: http://localhost:8002")
    print("✅ Fast and simple!")
    
    with socketserver.TCPServer(("", PORT), QuickHandler) as httpd:
        print(f"✅ Server started on port {PORT}")
        print("🔄 Waiting for requests...")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped")
            httpd.shutdown()
