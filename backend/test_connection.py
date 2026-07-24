import requests
import os
from dotenv import load_dotenv

load_dotenv()

# MODIFIED: a real-looking API key was hardcoded here in plaintext.
# Removed and replaced with an env var read. If that key was ever
# live, rotate/revoke it in Plane's workspace settings — it has
# been sitting in this file in plaintext.
API_KEY = os.getenv("PLANE_API_KEY", "")

headers = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}

url = "https://api.plane.so/api/v1/workspaces/pace_project/projects/"

response = requests.get(url, headers=headers)

print("Status:", response.status_code)
print(response.text)