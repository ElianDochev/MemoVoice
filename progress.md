# Progress Log

## Step 1: Project Structure and Docker Setup

- Created `app/` directory for the Streamlit app and supporting modules.
- Added `app/Dockerfile` for a Python 3.11-based Streamlit app container.
- Added `app/requirements.txt` with initial dependencies (`streamlit`, `requests`).
- Added `docker-compose.yml` with two services: `ollama` (model server) and `app` (Streamlit app), plus a shared volume for Ollama model cache.
- Added `app/prompts.py` with the exact system prompts for script generation and revision, as specified in the plan.

**Next:** Implement the MVP: Streamlit UI to collect input and call Ollama to generate a French script.
