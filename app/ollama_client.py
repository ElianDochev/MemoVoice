import os
import json
import requests

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

class OllamaClient:
    def __init__(self, base_url=OLLAMA_BASE_URL, model=OLLAMA_MODEL):
        self.base_url = base_url.rstrip("/")
        self.model = model

    def generate_script(self, system_prompt, user_prompt, timeout=60, retries=2):
        url = f"{self.base_url}/api/generate"
        prompt = f"{system_prompt}\n\n{user_prompt}"
        payload = {
            "model": self.model,
            "prompt": prompt,
            # Request a single JSON object instead of streaming NDJSON.
            "stream": False,
        }
        for attempt in range(retries + 1):
            try:
                resp = requests.post(url, json=payload, timeout=timeout)
                resp.raise_for_status()
                data = self._parse_response_json(resp)
                if "response" in data:
                    return data["response"].strip()
                if "message" in data and "content" in data["message"]:
                    return data["message"]["content"].strip()
                raise RuntimeError("Unexpected Ollama API response format.")
            except Exception as e:
                if attempt == retries:
                    raise RuntimeError(f"Ollama API failed after {retries+1} attempts: {e}")
        return None

    def _parse_response_json(self, resp):
        try:
            return resp.json()
        except ValueError:
            # Fallback for NDJSON stream responses (one JSON object per line).
            chunks = []
            for line in resp.text.splitlines():
                line = line.strip()
                if not line:
                    continue
                obj = json.loads(line)
                if "response" in obj:
                    chunks.append(obj["response"])
                elif "message" in obj and "content" in obj["message"]:
                    chunks.append(obj["message"]["content"])
            if chunks:
                return {"response": "".join(chunks)}
            raise
