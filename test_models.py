import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")
client = InferenceClient(token=HF_TOKEN)

models_to_try = [
    "Qwen/Qwen2.5-72B-Instruct",
    "Qwen/Qwen2.5-7B-Instruct",
    "microsoft/Phi-3-mini-4k-instruct",
    "google/gemma-1.1-7b-it",
    "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    "tiiuae/falcon-7b-instruct",
    "mistralai/Mistral-7B-Instruct-v0.3"
]

messages = [{"role": "user", "content": "Hello"}]

for model in models_to_try:
    try:
        print(f"Trying {model}...")
        res = client.chat_completion(messages=messages, model=model, max_tokens=10)
        print(f"SUCCESS with {model}: {res.choices[0].message.content}")
        break
    except Exception as e:
        print(f"FAILED {model}: {e}")
