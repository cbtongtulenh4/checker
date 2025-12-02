import sys
import os
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Add the directory containing fsmvid.py to sys.path
# Structure: tool-hub/server/media_server.py -> tool-hub/backend/api-webs/fsmvid.py
# We need to add tool-hub/backend/api-webs to path
current_dir = os.path.dirname(os.path.abspath(__file__))
backend_path = os.path.join(current_dir, "..", "backend", "api-webs")
sys.path.append(backend_path)

try:
    from fsmvid import FSMVIDDown
except ImportError:
    # Fallback if the path resolution fails or running from a different context
    print(f"Warning: Could not import fsmvid from {backend_path}. Checking current directory...")
    try:
        from fsmvid import FSMVIDDown
    except ImportError:
        print("Error: Could not import FSMVIDDown. Make sure fsmvid.py is accessible.")
        sys.exit(1)

app = FastAPI(title="Media Server", description="High-performance media download server")

class DownloadRequest(BaseModel):
    url: str
    platform: str = "youtube"  # Default to youtube, can be tiktok, etc.


# Initialize the downloader globally. 
# Since FSMVIDDown is a Singleton, this instance will be shared.
# Even if we called FSMVIDDown() inside the handler, it would return this same instance,
# but doing it here is more explicit and slightly more efficient.
downloader = FSMVIDDown()

@app.post("/download")
async def download_media(request: DownloadRequest):
    """
    Download media information from the specified URL.
    Handles high concurrency by using the optimized FSMVIDDown class.
    """
    try:
        result = await downloader.download(request.platform, request.url)
        return result
    except Exception as e:
        # Log the error (in a real app, use a proper logger)
        print(f"Error processing request for {request.url}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    # Run with multiple workers if needed for CPU bound tasks, 
    # but since this is mostly IO bound (network requests), async is fine with 1 worker.
    # However, for "500-1000 concurrent requests", we rely on asyncio's concurrency.
    # Uvicorn is an ASGI server that handles async well.
    uvicorn.run(app, host="0.0.0.0", port=8000)
