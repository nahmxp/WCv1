import requests

OLLAMA_API_URL = "http://localhost:11434/api/generate"

def get_ollama_models():
    resp = requests.get("http://localhost:11434/api/tags")
    resp.raise_for_status()
    tags = resp.json().get('models', [])
    return [tag['name'] for tag in tags]

def process_with_llm(model, prompt, content):
    payload = {
        "model": model,
        "prompt": prompt + "\n" + content,
        "stream": False
    }
    resp = requests.post(OLLAMA_API_URL, json=payload)
    resp.raise_for_status()
    return resp.json().get('response', '').strip()
