---
title: AI Multi-Tool Hub
emoji: 🧩
colorFrom: purple
colorTo: indigo
sdk: streamlit
sdk_version: "1.55.0"
python_version: "3.13"
app_file: app.py
pinned: false
---

# AI Multi-Tool Hub

This project is a **4-in-1 AI application** powered by the **Hugging Face Inference API**. It offers a premium custom web interface and a fallback Streamlit interface.

## Features

This application contains four powerful AI utilities:
1. **Text Summarizer**: Given a long block of text, this tool uses AI to extract a concise, accurate summary.
2. **Idea Generator**: Brainstorm fresh, creative ideas based on a topic formatted as a numbered list.
3. **Simple Chatbot**: Engage in an open-ended dialogue with a helpful AI assistant.
4. **Language Translator**: Translate text between multiple global languages instantly.

## 🛠️ Models Used
All tools are powered by the **Qwen 2.5 72B Instruct** model via Hugging Face's Inference-as-a-Service, ensuring high-quality responses and fast inference.

## Setup & Execution

### 1. Identify Hugging Face Token
You will need a Hugging Face Access Token to use the Inference APIs without strict rate limits. 
- Go to [Hugging Face Settings -> Tokens](https://huggingface.co/settings/tokens) and generate a new token (Read access is fine).
- Duplicate the `.env.example` file and rename it to `.env`.
- Paste your token into the `.env` file where it says `HF_TOKEN=your_token_here`.

### 2. Install Dependencies
Ensure you have Python installed. Install the required packages via standard pip installation:
```bash
pip install -r requirements.txt
```

### 3. Run the Application
You have two options to run the application:

#### Option A: Modern Web Interface (Recommended)
This uses a custom HTML frontend with a Flask backend for a premium look and feel.
```bash
python server.py
```
Then visit: **http://localhost:5001**

#### Option B: Classic Streamlit Interface
This uses the standard Streamlit interface.
```bash
streamlit run app.py
```
This will open up a new tab in your default web browser!
