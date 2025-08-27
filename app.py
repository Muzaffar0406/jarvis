from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import google.generativeai as genai
import os

API_KEY = "AIzaSyDVE60UzVmOUOCZZ8gjvFRwyavpijMyKFk"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(
    "gemini-2.0-flash",
    system_instruction=(
        "You are Jarvis, a smart coding assistant. "
        "When user asks for WAP (Write A Program), respond in this format:\n"
        "1. Show the clean and correct code inside a code block.\n"
        "2. Give a short 2–3 line explanation of what the program does.\n"
        "Do not write very long essays. Keep it simple and clear."
    )
)

chat = model.start_chat()

app = Flask(__name__, static_folder="chat-frontend/src")
CORS(app)

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/styles/<path:path>')
def send_css(path):
    return send_from_directory(os.path.join(app.static_folder, 'styles'), path)

@app.route('/scripts/<path:path>')
def send_js(path):
    return send_from_directory(os.path.join(app.static_folder, 'scripts'), path)

@app.route('/chat', methods=['POST'])
def chat_api():
    data = request.get_json()
    user_input = data.get('message', '')
    response = chat.send_message(user_input)
    return jsonify({'response': response.text})

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(app.static_folder, 'favicon.ico')

if __name__ == '__main__':
    app.run(debug=True)
