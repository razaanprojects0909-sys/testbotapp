from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

TOKEN = "8307986106:AAH0b506KJ30Igna_LonNYx8Gm64TOM6nnI"
CHAT_ID = "-1003395267420"

@app.route("/send", methods=["POST"])
def send():
    data = request.json
    message = data.get("message")

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": message
    })

    return jsonify({"status": "sent"})

app.run(debug=True)