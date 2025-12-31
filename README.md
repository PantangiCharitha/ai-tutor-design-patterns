# AI Tutor for Software Design Patterns

A B.Tech 3rd-year capstone project that helps students identify appropriate software design patterns based on their problem statements using NLP and rule-based classification.

## Tech Stack

### Frontend
- React.js
- Vite
- Tailwind CSS
- Responsive UI

### Backend
- Python
- FastAPI

### AI/NLP
- NLP-based requirement extraction
- Rule-based classification for GoF patterns

### Database
- SQLite

## Testing

### Backend Tests
```bash
cd backend
pip install pytest
pytest tests/ -v
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Documentation

- [API Documentation](./docs/API_DOCUMENTATION.md) - Complete API reference
- [User Guide](./docs/USER_GUIDE.md) - Detailed usage instructions

## Project Structure

```
ai-tutor-design-patterns/
├── frontend/                    # React frontend application
│   ├── src/
│   │   ├── components/          # Reusable UI components
│   │   │   ├── __tests__/      # Component tests
│   │   │   ├── AnalysisForm.jsx
│   │   │   ├── ResultsDisplay.jsx
│   │   │   ├── Header.jsx
│   │   │   └── Footer.jsx
│   │   ├── pages/              # Page components
│   │   ├── utils/              # Utility functions
│   │   │   └── api.js          # API integration
│   │   ├── styles/             # Custom styles
│   │   ├── App.jsx             # Main App component
│   │   └── main.jsx            # Entry point
│   ├── public/                 # Static assets
│   ├── package.json            # Frontend dependencies
│   ├── vite.config.js          # Vite configuration
│   └── tailwind.config.js      # Tailwind CSS configuration
├── backend/                     # Python FastAPI backend
│   ├── app/
│   │   ├── models/             # Pydantic models
│   │   │   └── pattern.py
│   │   ├── routers/            # API route handlers
│   │   │   └── analyze.py
│   │   ├── services/           # Business logic
│   │   │   └── pattern_analyzer.py
│   │   └── utils/              # Utility functions
│   │       └── text_processor.py
│   ├── tests/                  # Test files
│   │   ├── test_pattern_analyzer.py
│   │   └── test_api.py
│   ├── data/                   # Pattern definitions and rules
│   ├── main.py                 # FastAPI application entry point
│   ├── requirements.txt        # Python dependencies
│   └── config.py               # Configuration settings
├── docs/                       # Project documentation
│   ├── API_DOCUMENTATION.md
│   └── USER_GUIDE.md
├── .gitignore                  # Git ignore file
└── README.md                   # This file
```

## Features

1. **Web Interface**
   - Text area for software problem statement input
   - Submit button for analysis
   - Results display page

2. **Backend API**
   - POST /analyze endpoint
   - NLP processing of problem statements
   - Design pattern recommendation engine

3. **Output**
   - Recommended pattern name
   - Pattern category (Creational/Structural/Behavioral)
   - Detailed explanation
   - Code example
   - Confidence score

## Getting Started

1. Clone the repository
2. Set up the frontend (instructions below)
3. Set up the backend (instructions below)
4. Run both applications
5. Access the web interface

## Architecture

The project follows a clean architecture pattern:
- **Frontend**: React components for UI
- **Backend**: FastAPI for REST API
- **Services**: Business logic for pattern analysis
- **Models**: Data models and database schema
- **Utils**: Shared utilities and helpers
