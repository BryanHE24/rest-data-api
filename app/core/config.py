from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    Application Settings Configuration.
    
    Reads configuration from environment variables automatically.
    If not found, defaults to the values defined here.
    """
    
    # General Project Info
    PROJECT_NAME: str = "RESTful Data API"
    VERSION: str = "0.1.0"
    
    # API Configuration
    # This prefix will be used for all future routes (e.g., /api/v1/health)
    API_V1_STR: str = "/api/v1"

    # Enforce case sensitivity for environment variables
    model_config = {"case_sensitive": True}

# Instantiate the settings to be imported into other files
settings = Settings()