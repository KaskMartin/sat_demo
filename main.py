from fastapi import FastAPI

app = FastAPI(title="Health API", description="Simple API with health endpoint")

@app.get("/health")
async def health_check():
    """Health check endpoint that returns 200 OK"""
    return {"status": "ok", "message": "Service is healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
