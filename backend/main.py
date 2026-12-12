import mimetypes
import os
import shutil
import socket
import tempfile
import threading
import webbrowser
from pathlib import Path
from urllib.parse import urlsplit
from fastapi import FastAPI, UploadFile, File, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware
from pydantic import BaseModel
from rag import StudyBuddyRAG

app = FastAPI(title="AI Study Buddy API")

# CORS setup (allow frontend)
HOST = "127.0.0.1"  # This computer only, not the local network
STATIC_DIR = Path(__file__).resolve().parent / "static"  # Built frontend


@app.middleware("http")
async def block_other_websites(request: Request, call_next):
    """Refuse requests that a browser sends on behalf of a different website."""
    origin = request.headers.get("origin")
    if origin and urlsplit(origin).netloc != request.headers.get("host"):
        return JSONResponse({"detail": "Forbidden"}, status_code=403)
    return await call_next(request)


# Only answer to local names, so another domain can't be pointed at this server.
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])

# Initialize RAG engine
# In a real app, this might be a singleton or dependency injected
rag_engine = StudyBuddyRAG()

class ChatRequest(BaseModel):
    query: str

@app.get("/health")
def health_check():
    return {"status": "ok", "ollama_status": "unknown"} # TODO: check ollama

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    # Save file temporarily
    # Our own temporary name: the uploaded filename is never used as a path.
    handle, file_location = tempfile.mkstemp(suffix=".pdf")
    try:
        with os.fdopen(handle, "wb") as file_object:
            shutil.copyfileobj(file.file, file_object)
        
        # Process PDF
        num_docs = rag_engine.ingest_pdf(file_location)
        
        return {"message": "PDF uploaded and processed successfully", "chunks_processed": num_docs}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(file_location):
            os.remove(file_location)

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        response = rag_engine.ask(request.query)
        return {"answer": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Mounted last so the API routes above take priority.
# Some Windows machines report the wrong type for .js, which leaves a blank page.
mimetypes.add_type("text/javascript", ".js")
if STATIC_DIR.is_dir():
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="frontend")


def open_port(preferred: int = 8000) -> int:
    """Use the preferred port if it is free, otherwise any free one."""
    for port in (preferred, 0):
        with socket.socket() as s:
            try:
                s.bind((HOST, port))
                return s.getsockname()[1]
            except OSError:
                continue
    raise RuntimeError("No free port available")


if __name__ == "__main__":
    import uvicorn

    # Set PORT to pin the port (the frontend dev server expects 8000).
    port = int(os.getenv("PORT") or open_port())
    url = f"http://{HOST}:{port}"
    server = uvicorn.Server(uvicorn.Config(app, host=HOST, port=port))

    def open_browser():
        while not server.started and not server.should_exit:
            threading.Event().wait(0.2)
        if server.started:
            print(f"\nStudy Buddy is running at {url}  (press Ctrl+C to stop)\n")
            if os.getenv("NO_BROWSER") != "1":
                webbrowser.open(url)

    threading.Thread(target=open_browser, daemon=True).start()
    server.run()
