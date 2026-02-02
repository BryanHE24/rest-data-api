from fastapi import FastAPI

# ------------------------------------------------------------------------------
# APP INITIALIZATION
# ------------------------------------------------------------------------------
# We instantiate the FastAPI class.
# 'title' and 'version' are metadata used in the auto-generated documentation.
app = FastAPI(
    title="RESTful Data API",
    description="A professional backend service for Cycle 3.",
    version="0.1.0"
)

# ------------------------------------------------------------------------------
# ROOT ROUTE
# ------------------------------------------------------------------------------
@app.get("/")
async def root():
    """
    Root Endpoint.
    
    Purpose:
        Provides a simple verification that the API is running and reachable.
    
    Returns:
        dict: A standard JSON response containing a welcome message.
    """
    # We return a standard Python dictionary.
    # FastAPI automatically converts this to JSON format (application/json).
    return {"message": "System is online", "status": "active"}