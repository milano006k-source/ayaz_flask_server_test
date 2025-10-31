from flask import Flask, request, jsonify
import os, requests
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    if not user_message:
        return jsonify({'response': 'Пустое сообщение'}), 400

    api_key = os.getenv("GROQ_API_KEY")
    # пока тестовый ответ
    return jsonify({'response': f'Сервер получил: {user_message}'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    