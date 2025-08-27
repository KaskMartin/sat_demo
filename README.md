# FastAPI Health Endpoint

A simple FastAPI application with a health check endpoint.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

### Option 1: Using uvicorn directly
```bash
uvicorn main:app --reload
```

### Option 2: Using Python
```bash
python main.py
```

The application will start on `http://localhost:8000`

## Endpoints

- **GET /health** - Health check endpoint that returns 200 OK
- **GET /docs** - Interactive API documentation (Swagger UI)
- **GET /redoc** - Alternative API documentation

## Testing the Health Endpoint

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "ok",
  "message": "Service is healthy"
}
```
