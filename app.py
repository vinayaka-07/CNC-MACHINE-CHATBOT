from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure Google Gemini API
API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in environment variables. Please set it in a .env file.")
genai.configure(api_key=API_KEY)

# Initialize the Generative Model
model = genai.GenerativeModel('models/gemini-1.5-flash-latest')
chat = model.start_chat(history=[])

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat_api():
    data = request.json
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'response': "Please enter a message."})

    try:
        # Send message to Gemini API and get response
        # We'll prepend a system instruction to focus on CNC machines
        prompt = f"As a CNC machine information chatbot, answer the following question about CNC machines: {user_message}"
        response = chat.send_message(prompt)
        text_response = response.text
    except Exception as e:
        print(f"Error communicating with Gemini API: {e}")
        text_response = "I'm sorry, I couldn't connect to the AI service. Please try again later."
    
    return jsonify({'response': text_response})

if __name__ == '__main__':
    app.run(debug=True) 