# AI Study Buddy

A local RAG (Retrieval-Augmented Generation) application that lets you chat with your PDF documents using a local LLM.

## Prerequisites

1.  **Python 3.10+**
2.  **Node.js & npm** (v18+ recommended)
3.  **Ollama**:
    -   Download and install from [ollama.com](https://ollama.com/)
    -   Pull the required model:
        ```bash
        ollama pull qwen3.5:2b
        ```
    -   Use a recent Ollama release; older ones cannot load newer models.
    -   Make sure the Ollama service is running.

## Setup Instructions

### Backend

1.  Navigate to the backend directory:
    ```bash
    cd backend
    ```

2.  Create a virtual environment:
    ```bash
    # Windows
    python -m venv venv
    
    # macOS/Linux
    python3 -m venv venv
    ```

3.  Activate the virtual environment:
    ```bash
    # Windows
    venv\Scripts\activate
    
    # macOS/Linux
    source venv/bin/activate
    ```

4.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

5.  Run the server:
    ```bash
    python main.py
    ```
    The backend API will run at `http://localhost:8000`.

### Choosing a model

The default is `qwen3.5:2b`. To use another, pull it and set `OLLAMA_MODEL` before starting the server:

| Model | Approx. download | When to use it |
|---|---|---|
| `qwen3.5:0.8b` | 1.2 GB | Low-memory machines |
| `qwen3.5:2b` | 2.7 GB | Default |
| `qwen3.5:4b` | 3.3 GB | Better answers, slower |
| `gemma4:e2b-it-qat` | 4.3 GB | Alternative from Google |

```bash
# macOS/Linux
OLLAMA_MODEL=qwen3.5:4b python main.py

# Windows PowerShell
$env:OLLAMA_MODEL="qwen3.5:4b"; python main.py
```

Optional settings:
- `OLLAMA_NUM_CTX` (default `8192`): context window in tokens.
- `OLLAMA_THINK` (default `false`): set to `true` to let thinking models reason before answering.

### Frontend

1.  Navigate to the frontend directory:
    ```bash
    cd frontend
    ```

2.  Install dependencies:
    ```bash
    npm install
    ```

3.  Run the development server:
    ```bash
    npm run dev
    ```
    The frontend will run at `http://localhost:5173` (check the terminal for the exact URL).

## Usage

1.  Ensure both the backend and frontend servers are running.
2.  Open your browser and navigate to the frontend URL (e.g., `http://localhost:5173`).
3.  Upload a PDF document using the file input.
4.  Wait for the processing notification.
5.  Type your question in the chat box and hit Send to chat with your document!

## Notes

-   The application uses a local ChromaDB instance stored in `backend/chroma_db` to store vector embeddings.
-   Temporary files are handled cleanly, but if the server crashes during upload, you might see `temp_*` files in the backend directory.