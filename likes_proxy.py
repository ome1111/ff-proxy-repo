import os
import json
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
# CORS সকলের জন্য উন্মুক্ত করা হলো, কারণ Telegram Bot এবং Render উভয়ই অন্য ডোমেন থেকে রিকোয়েস্ট করবে
CORS(app) 

# freefiremania-এর সার্ভারের লাইক পাঠানোর endpoint
TARGET_URL = "https://www.freefiremania.com.br/paginas/free-fire-ferramenta-ganhar-likes-add.php"
DEFAULT_REGION = "0" 

@app.route('/send-free-fire-likes', methods=['POST'])
def send_likes_request():
    try:
        data = request.get_json()
        player_id = data.get('id')

        if not player_id or len(player_id) < 8:
            return jsonify({"status": "error", "message": "সঠিক প্লেয়ার আইডি দিন।"}), 400

        payload = {"id": player_id, "regiao": DEFAULT_REGION}

        response = requests.post(TARGET_URL, json=payload, timeout=10)
        response.raise_for_status()
        
        return jsonify(response.json()), 200

    except Exception as e:
        return jsonify({"status": "error", "message": f"প্রক্সি এরর: {e}"}), 500

if __name__ == '__main__':
    # সার্ভারটি http://localhost:5000 এ চলবে
    app.run(host='0.0.0.0', port=5000, debug=True)
