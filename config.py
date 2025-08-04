"""
Configuration and environment variable loading for the podcast sentiment analysis project.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for managing API keys and settings."""
    
    # OpenAI API Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY') or os.getenv('CHATGPT_KEY')
    
    # Spotify API Configuration (for future use)
    SPOTIFY_CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID')
    SPOTIFY_CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET')
    
    @classmethod
    def validate_config(cls):
        """Validate that required API keys are present."""
        errors = []
        
        if not cls.OPENAI_API_KEY:
            errors.append("OPENAI_API_KEY or CHATGPT_KEY not found in environment variables")
        
        if errors:
            raise ValueError(f"Configuration errors:\n" + "\n".join(f"- {error}" for error in errors))
        
        return True

def get_openai_client():
    """Get configured OpenAI client."""
    try:
        from openai import OpenAI
        Config.validate_config()
        return OpenAI(api_key=Config.OPENAI_API_KEY)
    except ImportError:
        raise ImportError("OpenAI library not installed. Run: pip install openai")
    except ValueError as e:
        raise ValueError(f"Configuration error: {e}")

# For backward compatibility with older openai library versions
def setup_openai_legacy():
    """Setup legacy openai library (pre-1.0) configuration."""
    try:
        import openai
        Config.validate_config()
        openai.api_key = Config.OPENAI_API_KEY
        return openai
    except ImportError:
        raise ImportError("OpenAI library not installed. Run: pip install openai")
    except ValueError as e:
        raise ValueError(f"Configuration error: {e}")