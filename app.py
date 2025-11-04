# -*- coding: utf-8 -*-

from flask import Flask, request, jsonify
from chatbot import chatbot_response

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    if data:
        message = data.get('message', '').lower()
        response = chatbot_response(message)
        return jsonify({'response': response})
    return jsonify({'response': 'Invalid request'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
