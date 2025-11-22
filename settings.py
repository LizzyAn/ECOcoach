import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///ecocoach.db")
    DEBUG = os.getenv("DEBUG", "False") == "True"
    
    # Agent configurations
    MODEL_NAME = "gemini-pro"
    TEMPERATURE = 0.7
    MAX_TOKENS = 1024

settings = Settings()