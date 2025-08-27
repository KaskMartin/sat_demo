from fastapi import FastAPI, HTTPException, Query
import httpx
from typing import List, Dict, Any, Optional
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI(title="Satellite Tracking API", description="API for tracking satellites using N2YO data")

# Tallinn coordinates
TALLINN_LAT = 59.436962
TALLINN_LNG = 24.753574
TALLINN_ALT = 0  # Sea level

@app.get("/health")
async def health_check():
    """Health check endpoint that returns 200 OK"""
    return {"status": "ok", "message": "Service is healthy"}

@app.get("/satellites/tallinn")
async def get_satellites_around_tallinn(
    page: int = Query(default=1, ge=1, description="Page number (starts from 1)"),
    page_size: int = Query(default=50, ge=1, le=100, description="Number of satellites per page (max 100)")
):
    """
    Get list of satellites visible around Tallinn in the next 15 minutes.
    Uses N2YO API to fetch satellite positions.
    Returns paginated results with default page size of 50.
    """
    # Get API key from environment variable
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=500, 
            detail="API key not configured. Please set API_KEY in your .env file."
        )
    
    # N2YO API base URL
    base_url = "https://api.n2yo.com/rest/v1/satellite"
    
    try:
        async with httpx.AsyncClient() as client:
            # Get satellites above Tallinn with 90-degree radius (all visible satellites)
            # Using category 0 for all categories
            url = f"{base_url}/above/{TALLINN_LAT}/{TALLINN_LNG}/{TALLINN_ALT}/90/0"
            params = {"apiKey": api_key}
            
            response = await client.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            # Filter satellites that are likely to be visible in the next 15 minutes
            # We'll consider satellites with altitude < 2000km as potentially visible
            visible_satellites = []
            
            if "above" in data:
                for satellite in data["above"]:
                    # Filter by altitude (lower altitude satellites are more likely to be visible)
                    if satellite.get("satalt", 0) < 2000:
                        visible_satellites.append({
                            "satid": satellite.get("satid"),
                            "satname": satellite.get("satname"),
                            "intDesignator": satellite.get("intDesignator"),
                            "launchDate": satellite.get("launchDate"),
                            "satlat": satellite.get("satlat"),
                            "satlng": satellite.get("satlng"),
                            "satalt": satellite.get("satalt"),
                            "category": data.get("info", {}).get("category", "Unknown")
                        })
            
            # Calculate pagination
            total_satellites = len(visible_satellites)
            total_pages = (total_satellites + page_size - 1) // page_size  # Ceiling division
            
            # Validate page number
            if page > total_pages and total_pages > 0:
                raise HTTPException(
                    status_code=400,
                    detail=f"Page {page} does not exist. Total pages: {total_pages}"
                )
            
            # Apply pagination
            start_index = (page - 1) * page_size
            end_index = start_index + page_size
            paginated_satellites = visible_satellites[start_index:end_index]
            
            return {
                "location": {
                    "name": "Tallinn",
                    "latitude": TALLINN_LAT,
                    "longitude": TALLINN_LNG,
                    "altitude": TALLINN_ALT
                },
                "search_radius": 90,
                "pagination": {
                    "page": page,
                    "page_size": page_size,
                    "total_satellites": total_satellites,
                    "total_pages": total_pages,
                    "has_next": page < total_pages,
                    "has_previous": page > 1
                },
                "transactions_count": data.get("info", {}).get("transactionscount", 0),
                "satellites": paginated_satellites
            }
            
    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=e.response.status_code,
            detail=f"N2YO API error: {e.response.text}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching satellite data: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
