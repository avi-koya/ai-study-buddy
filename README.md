# AI Study Buddy

A local RAG (Retrieval-Augmented Generation) application that lets you chat with your PDF documents using a local LLM.

## Prerequisites

1.  **Python 3.8+**
2.  **Node.js & npm** (v18+ recommended)
3.  **Ollama**:
    -   Download and install from [ollama.com](https://ollama.com/)
    -   Pull the required model:
        ```bash
        ollama pull llama3.2:1b
        ```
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