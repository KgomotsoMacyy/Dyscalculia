from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import random

app = Flask(__name__)

# Configure AI
try:
    genai.configure(api_key="YOUR_GEMINI_API_KEY")
    model = genai.GenerativeModel('gemini-pro')
except:
    model = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    message = request.json['message']
    if model:
        response = model.generate_content(f"Explain math simply: {message}")
        return jsonify({'response': response.text})
    return jsonify({'response': 'AI not available'})

if __name__ == '__main__':
    app.run(debug=True)