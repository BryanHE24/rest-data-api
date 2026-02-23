from fastapi import FastAPI
from app.core.config import settings # import settings from config.py


# ------------------------------------------------------------------------------
# APP INITIALIZATION
# ------------------------------------------------------------------------------
# We instantiate the FastAPI class.
# 'title' and 'version' are metadata used in the auto-generated documentation.
# use the configuration variables instead of hardcoded strings.
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="A professional backend service for Cycle 3."
)
# ------------------------------------------------------------------------------
# ROOT ROUTE
# ------------------------------------------------------------------------------
@app.get("/")
async def root():
    """
    Root Endpoint.
    
    Purpose:
        Provides verification
    
    Returns:
        dict: A standard JSON response containing a welcome message.
    """
    # We return a standard Python dictionary.
    # FastAPI automatically converts this to JSON format (application/json).
    return {
        "message": "System is online", "status": "active",
        "project": settings.PROJECT_NAME,
        "version": settings.VERSION

    }