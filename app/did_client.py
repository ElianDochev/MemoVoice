import os
import requests
import time

D_ID_API_KEY = os.getenv("D_ID_API_KEY")
D_ID_BASE_URL = os.getenv("D_ID_BASE_URL", "https://api.d-id.com")
DEFAULT_AVATAR_ID = "public_arthur_elegant@avt_ID2OaC"
DEFAULT_SENTIMENT_ID = "snt_7S61av"
POLL_INTERVAL = int(os.getenv("POLL_INTERVAL_SECONDS", 2))
POLL_TIMEOUT = int(os.getenv("POLL_TIMEOUT_SECONDS", 180))


class DIDClient:
    def __init__(self, api_key=D_ID_API_KEY, base_url=D_ID_BASE_URL, avatar_id=DEFAULT_AVATAR_ID, sentiment_id=DEFAULT_SENTIMENT_ID):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.avatar_id = avatar_id
        self.sentiment_id = sentiment_id
        self.headers = {"Authorization": f"Basic {self.api_key}", "Content-Type": "application/json"}

    def create_video(self, script_text):
        url = f"{self.base_url}/v4/avatars/{self.avatar_id}/videos"
        payload = {
            "script": {
                "type": "text",
                "input": script_text,
                "provider": {
                    "type": "elevenlabs",
                    "voice_id": "FN8ZAO0gN856TnQdex6l"
                }
            },
            "config": {"result_format": "mp4"}
        }
        if self.sentiment_id:
            payload["sentiment_id"] = self.sentiment_id
        resp = requests.post(url, json=payload, headers=self.headers, timeout=60)
        resp.raise_for_status()
        return resp.json()["id"]

    def poll_video(self, video_id):
        url = f"{self.base_url}/v4/videos/{video_id}"
        start = time.time()
        while True:
            resp = requests.get(url, headers=self.headers, timeout=30)
            resp.raise_for_status()
            data = resp.json()
            if data.get("status") == "done" and data.get("result_url"):
                return data["result_url"]
            if time.time() - start > POLL_TIMEOUT:
                raise TimeoutError("D-ID video generation timed out.")
            time.sleep(POLL_INTERVAL)
