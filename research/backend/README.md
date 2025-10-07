# FastAPI Backend with Dynatrace OpenTelemetry Integration

This is a basic FastAPI backend application with Dynatrace monitoring using OpenTelemetry.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
Create a `.env` file in the root directory with the following variables:
```
DT_ENDPOINT=https://your-environment.live.dynatrace.com/api/v2/otlp/v1/traces
DT_API_TOKEN=your-api-token
APP_NAME=FastAPI Backend
DEBUG=True
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Running the Application

Start the server:
```bash
uvicorn app.main:app --reload
```

The API will be available at http://localhost:8000

## API Documentation

Once the server is running, you can access:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Available Endpoints

- `GET /health`: Health check endpoint
- `GET /api/example`: Example endpoint with tracing
- `GET /api/items`: Get all items
- `GET /api/items/{item_id}`: Get a specific item

## Dynatrace Integration

The application uses OpenTelemetry with Dynatrace for monitoring. Make sure to:
1. Have a valid Dynatrace account
2. Configure the correct endpoint and API token in the `.env` file
3. The OpenTelemetry instrumentation will automatically monitor all endpoints and operations
4. View traces and metrics in your Dynatrace environment

## Monitoring Features

- Automatic instrumentation of all FastAPI endpoints
- Custom span attributes for better context
- Error tracking and reporting
- Performance metrics collection
- Distributed tracing support 