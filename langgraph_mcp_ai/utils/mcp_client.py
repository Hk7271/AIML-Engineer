import requests

BASE_URL = "http://127.0.0.1:8000"

def run_mcp(tool, text):
    return requests.post(
        f"{BASE_URL}/{tool}",
        json={"text": text}
    ).json()