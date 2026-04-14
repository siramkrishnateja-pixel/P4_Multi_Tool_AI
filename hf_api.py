import os
import streamlit as st
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

# Load local .env if it exists
load_dotenv()

# Priority: 
# 1. Streamlit Secrets (for Cloud deployment)
# 2. Environment Variables (for local .env or system vars)
HF_TOKEN = None

try:
    if "HF_TOKEN" in st.secrets:
        HF_TOKEN = st.secrets["HF_TOKEN"]
except Exception:
    # Not running in streamlit or secrets not set up
    pass

if not HF_TOKEN:
    HF_TOKEN = os.getenv("HF_TOKEN")

if not HF_TOKEN:
    st.error("⚠️ Hugging Face Token (HF_TOKEN) not found. If deployed, please add it to your platform's Secrets.")

# Model configurations
# You can change these to any Hugging Face model IDs
MODELS = {
    "chat": "Qwen/Qwen2.5-72B-Instruct",
    "summarize": "Qwen/Qwen2.5-72B-Instruct",
    "idea": "Qwen/Qwen2.5-72B-Instruct",
    "translate": "Qwen/Qwen2.5-72B-Instruct" 
}

# Initialize client. The token is automatically picked up from HF_TOKEN env var if left empty,
# but passing it explicitly is safer.
client = InferenceClient(token=HF_TOKEN)

def summarize_text(text: str) -> str:
    """Summarizes text using the designated summarization model."""
    if not text.strip():
        return "Please provide text to summarize."
        
    messages = [
        {"role": "system", "content": "You are an expert summarizer. Provide a concise summary of the provided text. Do not add any conversational filler, just the summary."},
        {"role": "user", "content": f"Summarize the following text:\n\n{text}"}
    ]
    try:
        response = client.chat_completion(
            messages=messages,
            model=MODELS["summarize"],
            max_tokens=300,
        )
        if not response.choices or not response.choices[0].message.content:
            return "The AI was unable to generate a summary. Please try again with different text."
            
        return response.choices[0].message.content
    except Exception as e:
        print(f"Summarization Error: {e}")
        return f"Error connecting to Hugging Face API: {str(e)}"

def generate_ideas(topic: str) -> str:
    """Generates ideas using a conversational model based on a topic."""
    if not topic.strip():
        return "Please provide a topic."
    
    # Using chat_completion for idea generation to ensure good formatting
    messages = [
        {"role": "system", "content": "You are a creative brainstorming assistant. Provide a numbered list of innovative ideas based on the user's topic."},
        {"role": "user", "content": f"Provide 5 fresh ideas for: {topic}"}
    ]
    try:
        response = client.chat_completion(
            messages=messages,
            model=MODELS["idea"],
            max_tokens=600,
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
         return f"Error connecting to Hugging Face API: {str(e)}"

def translate_text(text: str, target_lang: str) -> str:
    """Translates text to the target language."""
    if not text.strip():
        return "Please provide text to translate."
    
    messages = [
        {"role": "system", "content": f"You are a professional translator. Translate the given text into {target_lang}. Provide ONLY the translated text without any explanations or quotes."},
        {"role": "user", "content": text}
    ]
    try:
        response = client.chat_completion(
            messages=messages,
            model=MODELS["translate"],
            max_tokens=1000,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error connecting to Hugging Face API: {str(e)}"

def chat(messages: list) -> str:
    """
    Returns a chat response given a list of messages. 
    Messages format expected by huggingface: [{'role': 'user', 'content': 'hi'}]
    """
    try:
        response = client.chat_completion(
            messages=messages,
            model=MODELS["chat"],
            max_tokens=600,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error connecting to Hugging Face API: {str(e)}"
