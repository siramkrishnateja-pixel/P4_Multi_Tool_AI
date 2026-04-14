import os
import requests
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")

client = InferenceClient(token=HF_TOKEN)

try:
    print("Testing client.summarization...")
    res = client.summarization("This is a long piece of text that needs to be summarized. It goes on and on.", model="facebook/bart-large-cnn")
    print(f"SUCCESS: {res}")
except Exception as e:
    print(f"FAILED client.summarization: {e}")

# fallback to POST
try:
    print("\nTesting requests.post directly...")
    API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    payload = {"inputs": "This is a long piece of text that needs to be summarized. It goes on and on."}
    response = requests.post(API_URL, headers=headers, json=payload)
    print(f"SUCCESS requests: {response.json()}")
except Exception as e:
    print(f"FAILED requests: {e}")
