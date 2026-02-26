import os
import requests
from requests.auth import HTTPBasicAuth

key = os.getenv("D_ID_API_KEY")  # looks like: API_USER:API_PASSWORD
if not key or ":" not in key:
    raise ValueError("D_ID_API_KEY must be set as 'API_USER:API_PASSWORD'")

api_user, api_password = key.split(":", 1)

url = "https://api.d-id.com/expressives/avatars"  # V4 list avatars
resp = requests.get(url, auth=HTTPBasicAuth(api_user, api_password))

print(resp.status_code)
print(resp.text)