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
- **GET /satellites/tallinn/kml** - Export satellites as KML file for Google Maps (altitude < 1500km, 45° radius)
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

### KML Export Endpoint
```bash
# Export satellites as KML file (filtered by altitude and angle)
curl -o satellites_filtered.kml http://localhost:8000/satellites/tallinn/kml
```

**Filtering Criteria:**
- **Altitude**: Only satellites below 1500km (more likely to be visible)
- **Search Radius**: 45 degrees (only satellites directly overhead)
- **No Pagination**: Includes all satellites meeting the criteria

**How to use the KML file:**
1. Download the KML file using the endpoint above
2. Go to [Google Maps](https://maps.google.com)
3. Click on the menu (☰) and select "Your places"
4. Click on "Maps" tab and then "Create Map"
5. Click "Import" and upload your KML file
6. The satellites will appear as markers on the map

**KML Features:**
- Tallinn location marked with a red circle
- Satellites marked with colored circles based on launch date:
  - 🔴 Red: 1980 and earlier (oldest satellites)
  - 🟠 Orange: 1981-1990
  - 🟡 Yellow: 1991-2000
  - 🟢 Green: 2001-2010
  - 🔵 Blue: 2011-2020
  - 🟣 Purple: 2021 and later (newest satellites)
  - ⚫ Gray: Satellites with unknown launch date
- Click on any satellite marker to see detailed information
