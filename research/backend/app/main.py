from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from dynatrace import Dynatrace
import time

# Load environment variables
load_dotenv()

# Initialize Dynatrace SDK
dt = Dynatrace(
    environment_url=os.getenv("DT_ENVIRONMENT_URL"),
    api_token=os.getenv("DT_API_TOKEN")
)

# Create FastAPI app
app = FastAPI(
    title=os.getenv("APP_NAME", "FastAPI Backend"),
    description="Backend API with Dynatrace monitoring",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware for request timing
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    
    # Send custom metric to Dynatrace
    dt.metrics.send(
        metric_name="request_processing_time",
        value=process_time,
        dimensions={
            "endpoint": request.url.path,
            "method": request.method
        }
    )
    
    return response

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to the FastAPI backend!"}

# Example endpoint with Dynatrace monitoring
@app.get("/api/example")
async def example_endpoint():
    # Send custom event to Dynatrace
    dt.events.create(
        event_type="CUSTOM_INFO",
        title="Example Endpoint Called",
        description="The example endpoint was accessed",
        properties={
            "custom_property": "example_value"
        }
    )
    return {"message": "This is an example endpoint with Dynatrace monitoring"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 