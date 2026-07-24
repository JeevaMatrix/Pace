import requests
import os
from dotenv import load_dotenv

load_dotenv()

# MODIFIED: a real-looking API key was hardcoded here in plaintext.
# Removed and replaced with an env var read. If that key was ever
# live, rotate/revoke it in Plane's workspace settings — it has
# been sitting in this file in plaintext.
API_KEY = os.getenv("PLANE_API_KEY", "")

WORKSPACE = "pace_project"

PROJECT_ID = "556ad285-69ce-4079-ac42-c83b25e51ba7"

url = f"https://api.plane.so/api/v1/workspaces/{WORKSPACE}/projects/{PROJECT_ID}/issues/"

headers = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}

payload = {
    "name": "PACE API Integration Test",
    "description_html": "<p>This issue was created automatically by PACE.</p>",
    "priority": "high"
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print("Status Code:", response.status_code)
print(response.text)