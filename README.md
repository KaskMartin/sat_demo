# Satellite Tracking API

A FastAPI application that provides satellite tracking information using the N2YO API.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Get an API key from N2YO:
   - Register an account at [n2yo.com](https://n2yo.com)
   - Login and visit your profile page
   - Scroll down to generate an API key

3. Create a `.env` file with your API key:
```bash
cp env.example .env
```
Then edit the `.env` file and replace `your-n2yo-api-key-here` with your actual API key:
```
API_KEY=your-actual-api-key-here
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
- **GET /satellites/tallinn** - Get list of satellites visible around Tallinn (paginated, default 50 per page)
- **GET /docs** - Interactive API documentation (Swagger UI)
- **GET /redoc** - Alternative API documentation

## Testing the Endpoints

### Health Endpoint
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

### Satellite Endpoint
```bash
# Get first page with default 50 satellites per page
curl http://localhost:8000/satellites/tallinn

# Get specific page with custom page size
curl "http://localhost:8000/satellites/tallinn?page=2&page_size=25"
```

Expected response:
```json
{
  "location": {
    "name": "Tallinn",
    "latitude": 59.436962,
    "longitude": 24.753574,
    "altitude": 0
  },
  "search_radius": 90,
  "pagination": {
    "page": 1,
    "page_size": 50,
    "total_satellites": 150,
    "total_pages": 3,
    "has_next": true,
    "has_previous": false
  },
  "transactions_count": 1,
  "satellites": [
    {
      "satid": 25544,
      "satname": "SPACE STATION",
      "intDesignator": "1998-067A",
      "launchDate": "1998-11-20",
      "satlat": 59.1234,
      "satlng": 24.5678,
      "satalt": 408.5,
      "category": "ANY"
    }
  ]
}
```

**Query Parameters:**
- `page` (optional): Page number, starts from 1 (default: 1)
- `page_size` (optional): Number of satellites per page, max 100 (default: 50)
