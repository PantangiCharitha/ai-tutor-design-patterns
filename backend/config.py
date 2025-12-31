# Configuration settings for the application
import os

class Settings:
    # Application settings
    APP_NAME: str = "AI Tutor for Software Design Patterns"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # API settings
    API_PREFIX: str = "/api"
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # CORS settings
    ALLOWED_ORIGINS: list = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
    # Analysis settings
    MAX_RECOMMENDATIONS: int = 3
    MIN_CONFIDENCE_THRESHOLD: float = 0.1

settings = Settings()
