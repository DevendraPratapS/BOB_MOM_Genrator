import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings"""
    
    def __init__(self):
        # Claude (Anthropic) Configuration
        self.ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "demo")
        self.ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-20241022")
        
        # Database Configuration
        self.DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./mom.db")
        
        # Application Settings
        self.APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
        self.APP_PORT = int(os.getenv("APP_PORT", "8000"))
        self.DEBUG = os.getenv("DEBUG", "True").lower() == "true"
        
        # CORS Settings
        cors_str = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173")
        self.CORS_ORIGINS = [origin.strip() for origin in cors_str.split(",")]
        
        # File Upload Settings
        self.MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", "50"))
        
        # Security
        self.SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")

settings = Settings()

# Made with Bob
