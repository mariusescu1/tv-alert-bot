from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Citite din variabilele de mediu Railway (le setezi tu acolo)
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")


def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"Eroare Telegram: {e}")


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True)

    if not data:
        return "No data", 400

    message = data.get("message", "📈 Semnal primit!")
    send_telegram(message)
    print(f"Semnal primit si trimis: {message}")
    return "OK", 200


@app.route("/", methods=["GET"])
def home():
    return "Bot activ ✅", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
