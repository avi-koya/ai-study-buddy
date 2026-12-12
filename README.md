# AI Study Buddy

A local RAG (Retrieval-Augmented Generation) application that lets you chat with your PDF documents using a local LLM.

## Prerequisites

1.  **Python 3.10 to 3.13** (newer versions can't install the libraries yet)
2.  **Ollama**: install it from [ollama.com](https://ollama.com/), keep it running, then pull the model:
    ```bash
    ollama pull qwen3.5:2b
    ```

Node.js is **not** needed to run the app.

## Run the app

```bash
# macOS/Linux
cd backend
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

```powershell
# Windows PowerShell
cd backend
py -3.13 -m venv venv
.\venv\Scripts\python -m pip install -r requirements.txt
.\venv\Scripts\python main.py
```

Your browser opens to the app automatically. Upload a PDF, wait for it to process, then ask questions.
After the first setup, only the last command is needed (on macOS/Linux, `./venv/bin/python main.py`).

The server only accepts connections from your own computer. It uses port 8000, or another free port if that one is busy.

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

## Changing the frontend

This needs Node.js 20.19+. The built files in `backend/static` are what users get, so rebuild and commit them after any change.

```bash
cd frontend
npm install
npm run dev     # live reload; start the backend with PORT=8000
npm run build   # updates backend/static
```

## Notes

- Uploaded documents are indexed in `backend/chroma_db`. Every upload is added to the same index; delete that folder to start fresh.
