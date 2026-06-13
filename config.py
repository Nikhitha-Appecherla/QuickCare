"""
Configuration module for QuickCare application.
Handles all environment variables and application settings.
"""

import os
from dotenv import load_dotenv
import logging

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base configuration class."""
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('FLASK_DEBUG', True)
    
    # Google Gemini API Configuration
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # Logging Configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_DIR = 'logs'
    LOG_FILE = os.path.join(LOG_DIR, 'quickcare.log')
    
    # Data Configuration
    DATA_DIR = 'data'
    MEDICAL_DEPARTMENTS_FILE = os.path.join(DATA_DIR, 'medical_departments.json')
    FIRST_AID_GUIDES_FILE = os.path.join(DATA_DIR, 'first_aid_guides.json')
    USER_INTERACTIONS_FILE = os.path.join(DATA_DIR, 'user_interactions.json')
    
    @staticmethod
    def validate_config():
        """Validate that all required configurations are set."""
        if not Config.GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY is not set. "
                "Please configure it in .env file. "
                "See .env.example for reference."
            )
