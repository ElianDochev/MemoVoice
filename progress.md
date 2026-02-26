
# Progress Log

## Step 1: Project Structure and Docker Setup

- Created `app/` directory for the Streamlit app and supporting modules.
- Added `app/Dockerfile` for a Python 3.11-based Streamlit app container.
- Added `app/requirements.txt` with initial dependencies (`streamlit`, `requests`).
- Added `docker-compose.yml` with two services: `ollama` (model server) and `app` (Streamlit app), plus a shared volume for Ollama model cache.
- Added `app/prompts.py` with the exact system prompts for script generation and revision, as specified in the plan.

## Step 2: MVP - Streamlit Inputs to Ollama French Script

- Implemented `ollama_client.py` to wrap Ollama API chat endpoint, using the system prompt and user input.
- Created `main.py` with a Streamlit UI:
	- Inputs for subject and context
	- Button to generate script
	- Calls Ollama via the client and displays the generated French script
- Session state is used to store and display the script.

## Step 3: Approval and Revision Loop

- Updated `main.py` to add:
	- Approve button to mark script as approved
	- Revise button to show feedback input
	- Regenerate button to send feedback and previous script to Ollama using the revision system prompt
- Session state tracks approval, feedback, and previous script
- User can iterate until satisfied, then approve to continue

## Step 4: D-ID Video Generation and Polling

- Added `did_client.py` to wrap D-ID API for video creation and polling.
- Updated `.env.example` with all required D-ID and app environment variables.
- Integrated D-ID video generation into `main.py`:
	- After script approval, calls D-ID API to create video
	- Polls for video status and displays video when ready
	- Shows progress indicator during polling

## Step 5: Enable Video Download in Streamlit

- Updated `main.py` to add a download button after the video is displayed.
- The app fetches the video bytes and allows the user to download the MP4 file directly from the Streamlit interface.

**All major planned steps are now implemented.**
