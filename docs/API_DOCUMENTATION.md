# API Documentation

## AI Tutor for Software Design Patterns API

### Base URL
```
http://localhost:8000
```

### Overview
This API provides intelligent design pattern recommendations based on software problem statements using NLP analysis and rule-based classification.

---

## Endpoints

### 1. Health Check

**GET** `/health`

Check if the API server is running properly.

**Response:**
```json
{
  "status": "healthy"
}
```

---

### 2. Analyze Problem Statement

**POST** `/api/analyze`

Analyze a problem statement and get design pattern recommendations.

**Request Body:**
```json
{
  "problem_statement": "I need to ensure that only one instance of a database connection manager exists in my application."
}
```

**Response:**
```json
{
  "success": true,
  "recommendations": [
    {
      "pattern_name": "Singleton",
      "category": "Creational",
      "explanation": "Ensures a class has only one instance and provides a global point of access to it.",
      "example_code": "class Singleton:\n    _instance = None\n    \n    def __new__(cls):\n        if cls._instance is None:\n            cls._instance = super().__new__(cls)\n        return cls._instance",
      "confidence_score": 0.85,
      "key_indicators": ["only one instance", "global access point", "resource management"]
    }
  ],
  "processed_text": "I need to ensure that only one instance of a database connection manager exists in my application.",
  "analysis_time": 0.15
}
```

**Response Fields:**
- `success`: Boolean indicating if analysis was successful
- `recommendations`: Array of pattern recommendations (max 3)
- `processed_text`: The original problem statement
- `analysis_time`: Time taken for analysis in seconds

**Recommendation Fields:**
- `pattern_name`: Name of the design pattern
- `category`: Pattern category (Creational/Structural/Behavioral)
- `explanation`: Detailed explanation of the pattern
- `example_code`: Code implementation example
- `confidence_score`: Confidence score (0.0 to 1.0)
- `key_indicators`: Array of indicators that matched

---

### 3. Get Available Patterns

**GET** `/api/patterns`

Get list of all available design patterns with their information.

**Response:**
```json
{
  "patterns": [
    {
      "name": "Singleton",
      "category": "Creational",
      "explanation": "Ensures a class has only one instance and provides a global point of access to it."
    },
    {
      "name": "Factory Method",
      "category": "Creational",
      "explanation": "Defines an interface for creating an object but lets subclasses decide which class to instantiate."
    }
  ]
}
```

---

## Supported Design Patterns

### Creational Patterns
- **Singleton**: Ensures only one instance of a class
- **Factory Method**: Creates objects without specifying exact classes
- **Abstract Factory**: Creates families of related objects
- **Builder**: Constructs complex objects step by step

### Structural Patterns
- **Adapter**: Allows incompatible interfaces to work together
- **Decorator**: Adds functionality to objects dynamically
- **Facade**: Provides simplified interface to complex subsystem

### Behavioral Patterns
- **Observer**: Notifies multiple objects about state changes
- **Strategy**: Encapsulates algorithms and makes them interchangeable
- **Command**: Encapsulates requests as objects

---

## Error Handling

### HTTP Status Codes
- `200`: Success
- `422`: Validation Error (invalid request body)
- `500`: Internal Server Error

### Error Response Format
```json
{
  "detail": "Error message describing what went wrong"
}
```

---

## Rate Limiting
Currently, there are no rate limits implemented. However, in production, consider implementing rate limiting to prevent abuse.

---

## CORS Configuration
The API is configured to accept requests from:
- `http://localhost:3000`
- `http://127.0.0.1:3000`

---

## Usage Examples

### Using curl
```bash
# Health check
curl http://localhost:8000/health

# Analyze problem statement
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"problem_statement": "I need to notify multiple observers when state changes"}'

# Get all patterns
curl http://localhost:8000/api/patterns
```

### Using JavaScript (fetch)
```javascript
// Analyze problem statement
const response = await fetch('http://localhost:8000/api/analyze', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    problem_statement: 'I need to ensure only one instance exists'
  })
});

const result = await response.json();
console.log(result.recommendations);
```

---

## Interactive API Documentation
When the server is running, you can access the interactive API documentation at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
