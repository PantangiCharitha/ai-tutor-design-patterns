import http.server
import socketserver
import json
import urllib.parse
from urllib.parse import urlparse, parse_qs

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        print(f"🔍 GET request to: {self.path}")
        
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"message": "Backend is running!", "status": "healthy"}
            self.wfile.write(json.dumps(response).encode())
            print("✅ Sent root response")
            
        elif self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"status": "healthy", "server": "working"}
            self.wfile.write(json.dumps(response).encode())
            print("✅ Sent health response")
            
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
                        "description": "Ensures a class has only one instance"
                    },
                    {
                        "id": 2,
                        "name": "Factory Method",
                        "category": "Creational",
                        "description": "Creates objects without specifying exact class"
                    },
                    {
                        "id": 3,
                        "name": "Observer",
                        "category": "Behavioral",
                        "description": "Defines notification system between objects"
                    }
                ]
            }
            self.wfile.write(json.dumps(response).encode())
            print("✅ Sent patterns response")
            
        else:
            self.send_response(404)
            self.end_headers()
            print(f"❌ Unknown path: {self.path}")
    
    def do_POST(self):
        print(f"🔍 POST request to: {self.path}")
        
        if self.path == '/api/auth/signup':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            print(f"📋 Signup data received: {post_data}")
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {"id": 1, "email": "test@example.com", "username": "testuser"}
            self.wfile.write(json.dumps(response).encode())
            print("✅ Sent signup response")
            
        elif self.path == '/api/auth/login':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            print(f"📋 Login data received: {post_data}")
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {
                "access_token": "working_token_123",
                "token_type": "bearer",
                "expires_in": 1800,
                "user": {"id": 1, "email": "test@example.com", "username": "testuser"}
            }
            self.wfile.write(json.dumps(response).encode())
            print("✅ Sent login response")
            
        elif self.path == '/analyze':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            print(f"📋 Analysis data received: {post_data}")
            
            try:
                data = json.loads(post_data.decode('utf-8'))
                problem_statement = data.get('problem_statement', '')
                print(f"🔍 Problem statement: {problem_statement}")
                
                # Enhanced pattern analysis logic
                recommendations = []
                
                if 'single' in problem_statement.lower() or 'only one' in problem_statement.lower() or 'instance' in problem_statement.lower():
                    recommendations.append({
                        "pattern_name": "Singleton",
                        "category": "Creational",
                        "confidence_score": 85.5,
                        "explanation": "Your problem suggests needing only one instance of a class that can be accessed globally.",
                        "example_code": "class Singleton:\n    _instance = None\n    def __new__(cls):\n        if cls._instance is None:\n            cls._instance = super().__new__(cls)\n        return cls._instance\n    \n    @classmethod\n    def get_instance(cls):\n        return cls._instance()",
                        "key_indicators": ["single instance", "global access", "only one", "instance"]
                    })
                
                if 'create' in problem_statement.lower() or 'factory' in problem_statement.lower() or 'without specifying' in problem_statement.lower():
                    recommendations.append({
                        "pattern_name": "Factory Method",
                        "category": "Creational",
                        "confidence_score": 78.2,
                        "explanation": "Your problem involves object creation without specifying exact classes, providing flexibility in instantiation.",
                        "example_code": "class Creator:\n    def factory_method(self):\n        pass\n\nclass ConcreteCreator(Creator):\n    def factory_method(self):\n        return ConcreteProduct()\n\nclass ConcreteProduct:\n    def operation(self):\n        return 'Concrete product operation'",
                        "key_indicators": ["object creation", "factory", "without specifying class", "flexible instantiation"]
                    })
                
                if 'observer' in problem_statement.lower() or 'notify' in problem_statement.lower() or 'react' in problem_statement.lower() or 'automatically' in problem_statement.lower() or 'components' in problem_statement.lower():
                    recommendations.append({
                        "pattern_name": "Observer",
                        "category": "Behavioral",
                        "confidence_score": 92.1,
                        "explanation": "Your problem describes a notification system where multiple components need to react automatically to changes without tight coupling.",
                        "example_code": "class Subject:\n    def __init__(self):\n        self._observers = []\n    \n    def attach(self, observer):\n        self._observers.append(observer)\n    \n    def detach(self, observer):\n        self._observers.remove(observer)\n    \n    def notify(self, data=None):\n        for observer in self._observers:\n            observer.update(data)\n\nclass Observer:\n    def update(self, data):\n        pass\n\nclass InventoryService(Observer):\n    def update(self, order_data):\n        print(f'Updating inventory for order: {order_data}')\n\nclass EmailService(Observer):\n    def update(self, order_data):\n        print(f'Sending email notification for order: {order_data}')",
                        "key_indicators": ["notification", "observer", "update", "notify", "react", "automatically", "components"]
                    })
                
                # Default recommendation if no specific patterns found
                if not recommendations:
                    recommendations.append({
                        "pattern_name": "Strategy",
                        "category": "Behavioral",
                        "confidence_score": 65.0,
                        "explanation": "Consider using Strategy pattern for flexible algorithm selection and interchangeable behaviors.",
                        "example_code": "class Strategy:\n    def execute(self):\n        pass\n\nclass ConcreteStrategyA(Strategy):\n    def execute(self):\n        return 'Strategy A implementation'\n\nclass Context:\n    def __init__(self, strategy):\n        self._strategy = strategy\n    \n    def set_strategy(self, strategy):\n        self._strategy = strategy\n    \n    def execute_strategy(self):\n        return self._strategy.execute()",
                        "key_indicators": ["algorithm selection", "flexible", "interchangeable", "strategy"]
                    })
                
                response = {
                    "recommendations": recommendations,
                    "analysis_time": "2024-01-02T10:30:00Z",
                    "problem_statement": problem_statement,
                    "patterns_found": len(recommendations),
                    "success": True
                }
                
                print(f"✅ Generated {len(recommendations)} recommendations")
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())
                print("✅ Sent analysis response")
                
            except Exception as e:
                print(f"❌ Analysis error: {e}")
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                error_response = {"error": f"Analysis failed: {str(e)}", "success": False}
                self.wfile.write(json.dumps(error_response).encode())
        else:
            print(f"❌ Unknown POST path: {self.path}")
            self.send_response(404)
            self.end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

if __name__ == "__main__":
    PORT = 8001  # Use different port to avoid conflicts
    print("🚀 Starting WORKING Backend Server...")
    print("📡 Server will run on: http://localhost:8001")
    print("✅ Enhanced with detailed logging!")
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
