import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for the application"""
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    # Twilio Configuration
    TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
    TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
    TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
    
    # Google Cloud Configuration
    GOOGLE_CLOUD_PROJECT_ID = os.getenv('GOOGLE_CLOUD_PROJECT_ID')
    GOOGLE_APPLICATION_CREDENTIALS = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')
    GOOGLE_CLOUD_BUCKET_NAME = os.getenv('GOOGLE_CLOUD_BUCKET_NAME', f"{GOOGLE_CLOUD_PROJECT_ID}-startup-assessments")
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    
    # Application Configuration
    MAX_CONVERSATION_DURATION = int(os.getenv('MAX_CONVERSATION_DURATION', '1800'))  # 30 minutes
    QUESTION_TIMEOUT = int(os.getenv('QUESTION_TIMEOUT', '30'))  # 30 seconds per question
    
    # Startup Questions
    STARTUP_QUESTIONS = [
        "What is your startup idea and what problem does it solve?",
        "Who is your target market and how big is the opportunity?",
        "What makes your solution unique compared to existing alternatives?",
        "How do you plan to monetize your business?",
        "What is your go-to-market strategy?",
        "Who are your key team members and what are their backgrounds?",
        "What funding have you raised so far and what are your future funding plans?",
        "What are your key metrics and how do you measure success?",
        "What are the biggest challenges you're facing right now?",
        "Where do you see your company in 5 years?"
    ]
    
    @classmethod
    def validate_config(cls):
        """Validate that all required configuration is present"""
        required_vars = [
            'TWILIO_ACCOUNT_SID',
            'TWILIO_AUTH_TOKEN', 
            'TWILIO_PHONE_NUMBER',
            'GOOGLE_CLOUD_PROJECT_ID',
            'OPENAI_API_KEY'
        ]
        
        missing_vars = []
        for var in required_vars:
            if not getattr(cls, var):
                missing_vars.append(var)
        
        if missing_vars:
            raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
        
        return True
