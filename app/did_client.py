import os
import requests
import time
from requests.auth import HTTPBasicAuth

D_ID_API_KEY = os.getenv("D_ID_API_KEY")
D_ID_BASE_URL = os.getenv("D_ID_BASE_URL", "https://api.d-id.com")
DEFAULT_AVATAR_ID = os.getenv("D_ID_AVATAR_ID", "public_arthur_elegant@avt_ID2OaC")
DEFAULT_SENTIMENT_ID = os.getenv("D_ID_SENTIMENT_ID", "snt_7S61av")
POLL_INTERVAL = int(os.getenv("POLL_INTERVAL_SECONDS", 2))
POLL_TIMEOUT = int(os.getenv("POLL_TIMEOUT_SECONDS", 180))


class DIDClient:
    def __init__(self, api_key=D_ID_API_KEY, base_url=D_ID_BASE_URL, avatar_id=DEFAULT_AVATAR_ID, sentiment_id=DEFAULT_SENTIMENT_ID):
        if not api_key or ":" not in api_key:
            raise ValueError("D_ID_API_KEY must be set as 'API_USER:API_PASSWORD'")
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.avatar_id = avatar_id
        self.sentiment_id = sentiment_id
        api_user, api_password = self.api_key.split(":", 1)
        self.auth = HTTPBasicAuth(api_user, api_password)
        self.headers = {"Content-Type": "application/json"}

    def create_video(self, script_text):
        url = f"{self.base_url}/expressives"
        payload = {
            "avatar_id": self.avatar_id,
            "script": {
                "type": "text",
                "input": script_text
            },
            "sentiment_id": self.sentiment_id
        }
        resp = requests.post(url, json=payload, headers=self.headers, auth=self.auth, timeout=60)
        self._raise_for_status_with_body(resp)
        return resp.json()["id"]

    def poll_video(self, video_id):
        url = f"{self.base_url}/expressives/{video_id}"
        start = time.time()
        while True:
            resp = requests.get(url, headers=self.headers, auth=self.auth, timeout=30)
            self._raise_for_status_with_body(resp)
            data = resp.json()
            if data.get("status") == "done" and data.get("result_url"):
                return data["result_url"]
            if time.time() - start > POLL_TIMEOUT:
                raise TimeoutError("D-ID video generation timed out.")
            time.sleep(POLL_INTERVAL)

    @staticmethod
    def _raise_for_status_with_body(resp):
        try:
            resp.raise_for_status()
        except requests.HTTPError as e:
            body = resp.text[:500]
            raise requests.HTTPError(f"{e} | response body: {body}") from e
