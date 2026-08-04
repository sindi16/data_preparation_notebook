# test_ollama.py

import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "phi3:latest",
        "prompt": "What ingredients help treat acne?",
        "stream": False
    },
    timeout=120
)

print(response.json())