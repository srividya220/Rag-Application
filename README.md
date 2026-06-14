# RAG Application

This repository contains a simple Retrieval-Augmented Generation (RAG) setup using local Chroma embeddings and the Gemini API.

## Files

- `ingest.py`: loads a PDF, splits it into chunks, creates embeddings, and stores them in a Chroma vector database.
- `query.py`: loads the Chroma database, retrieves relevant chunks, and queries Gemini for an answer.
- `requirements.txt`: required Python packages.

## Setup

1. Create a Python virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Set your Google Gemini API key as an environment variable:
   ```powershell
   $env:GOOGLE_API_KEY = "YOUR_API_KEY"
   ```
   or add it to your system/user environment variables.

## Usage

### Ingest documents

```powershell
python ingest.py
```

### Query the RAG assistant

```powershell
python query.py
```

Type `exit` to quit the assistant.

## Notes

- The `db/` directory is used for Chroma persistence and is excluded via `.gitignore`.
- Replace `data/os_notes.pdf` in `ingest.py` with your own PDF source if needed.
