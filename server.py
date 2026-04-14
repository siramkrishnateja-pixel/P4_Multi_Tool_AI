import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
import hf_api

load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Serve the frontend
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/summarize', methods=['POST'])
def summarize():
    data = request.json
    text = data.get('text', '')
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    summary = hf_api.summarize_text(text)
    return jsonify({'result': summary})

@app.route('/api/idea', methods=['POST'])
def generate_ideas():
    data = request.json
    topic = data.get('topic', '')
    if not topic:
        return jsonify({'error': 'No topic provided'}), 400
    
    ideas = hf_api.generate_ideas(topic)
    return jsonify({'result': ideas})

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    messages = data.get('messages', [])
    if not messages:
        return jsonify({'error': 'No messages provided'}), 400
    
    response = hf_api.chat(messages)
    return jsonify({'result': response})

@app.route('/api/translate', methods=['POST'])
def translate():
    data = request.json
    text = data.get('text', '')
    target_lang = data.get('target_lang', 'French')
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    translated = hf_api.translate_text(text, target_lang)
    return jsonify({'result': translated})

if __name__ == '__main__':
    # Using port 5001 to avoid potential conflicts with other projects
    print("AI Multi-Tool Server running at: http://localhost:5001")
    app.run(host='0.0.0.0', port=5001, debug=True)
