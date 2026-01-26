import os
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rag import StudyBuddyRAG

app = FastAPI(title="AI Study Buddy API")

# CORS setup (allow frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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
    file_location = f"temp_{file.filename}"
    try:
        with open(file_location, "wb+") as file_object:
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

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
