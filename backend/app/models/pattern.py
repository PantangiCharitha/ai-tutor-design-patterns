from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class PatternCategory(str, Enum):
    CREATIONAL = "Creational"
    STRUCTURAL = "Structural"
    BEHAVIORAL = "Behavioral"

class PatternRecommendation(BaseModel):
    """Model for design pattern recommendation response"""
    pattern_name: str
    category: PatternCategory
    explanation: str
    example_code: str
    confidence_score: float
    key_indicators: List[str]
    
    class Config:
        json_schema_extra = {
            "example": {
                "pattern_name": "Singleton",
                "category": "Creational",
                "explanation": "Ensures a class has only one instance and provides global access to it.",
                "example_code": "class Singleton:\n    _instance = None\n    \n    def __new__(cls):\n        if cls._instance is None:\n            cls._instance = super().__new__(cls)\n        return cls._instance",
                "confidence_score": 0.85,
                "key_indicators": ["single instance", "global access", "resource management"]
            }
        }

class AnalysisRequest(BaseModel):
    """Model for analysis request"""
    problem_statement: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "problem_statement": "I need to ensure that only one instance of a database connection manager exists in my application."
            }
        }

class AnalysisResponse(BaseModel):
    """Model for analysis response"""
    success: bool
    recommendations: List[PatternRecommendation]
    processed_text: str
    analysis_time: float
