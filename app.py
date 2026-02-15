import os
from flask import Flask, request, jsonify

app = Flask(__name__)

device_status = "SAFE"


@app.route("/update", methods=["POST"])
def update():
    global device_status
    data = request.json

    if data and "status" in data:
        device_status = data["status"]
        return jsonify({"ok": True})

    return jsonify({"error": "bad request"}), 400


@app.route("/status")
def status():
    return jsonify({"status": device_status})


@app.route("/")
def home():
    return "BoxCenter Cloud Running 🚀"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # 👈 کلید حل معما
    app.run(host="0.0.0.0", port=port)
