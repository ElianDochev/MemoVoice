# LLM Script → D‑ID Video

A dockerized web app to generate short French video monologues using Llama 3.2 3B (via Ollama, model: `llama3.2:3b`) and D‑ID Expressive Avatars. Users enter a subject and context, get a French script, approve or revise it, and generate a video with a realistic avatar. Everything runs locally except the D‑ID API call.

## Features

- Enter a subject and context (French or English)
- Llama 3.2 3B (`llama3.2:3b`) generates a French monologue script (≤30s)
- Approve or revise the script with feedback
- On approval, generate a video using D‑ID V4 Expressive Avatars
- Polls for video completion and displays it in the app
- Download the final MP4 video
- Fully dockerized (Streamlit + Ollama)

## Quickstart

1. **Clone the repo**
2. **Copy and edit the environment file:**
   ```sh
   cp .env.example .env
   ```
   Fill in your D‑ID API key and avatar ID (see below).
3. **Start the app:**
   ```sh
   # GPU host
   docker compose --profile gpu up --build

   # CPU-only host
   docker compose --profile cpu up --build
   ```
   Docker Compose will automatically pull the correct Ollama image and model as needed.
4. Open [http://localhost:8501](http://localhost:8501) in your browser.

## Utilities

- `list-avatars.py`: Script to fetch and list all public available D‑ID expressive avatars (personas) via the D‑ID API.
- `results.json`: Example response/result file containing the output from `list-avatars.py` (all public avatars returned by the API). Use the avatar and sentiment IDs from this file to set the `D_ID_AVATAR_ID` and `D_ID_SENTIMENT_ID` environment variables for the app.

## Environment Variables

Copy `.env.example` to `.env` and fill in the required values:

### How to get a D‑ID API Key

- Sign up at [D‑ID Studio](https://studio.d-id.com/)
- Go to your account settings to create an API key
- Choose an avatar from the D‑ID dashboard and copy its ID

## Project Structure

```
.
├─ app/
│  ├─ main.py           # Streamlit app
│  ├─ did_client.py     # D‑ID API wrapper
│  ├─ ollama_client.py  # Ollama wrapper
│  ├─ prompts.py        # System prompts
│  ├─ requirements.txt
│  └─ Dockerfile
├─ docker-compose.yml
├─ .env.example
├─ plan.md
└─ README.md
```

## Notes

- All scripts are generated in French, regardless of input language.
- D‑ID API is a paid service (free tier available, but may be slow/limited).
- No user data is stored; everything runs in memory.

## License

MIT
