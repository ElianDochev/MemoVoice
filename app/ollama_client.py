import os
import requests

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11435")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

class OllamaClient:
    def __init__(self, base_url=OLLAMA_BASE_URL, model=OLLAMA_MODEL):
        self.base_url = base_url.rstrip("/")
        self.model = model

    def generate_script(self, system_prompt, user_prompt, timeout=60, retries=2):
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        }
        for attempt in range(retries + 1):
            try:
                resp = requests.post(url, json=payload, timeout=timeout)
                resp.raise_for_status()
                data = resp.json()
                return data["message"]["content"].strip()
            except Exception as e:
                if attempt == retries:
                    raise RuntimeError(f"Ollama API failed after {retries+1} attempts: {e}")
        return None
