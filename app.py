from flask import Flask, request, jsonify

app = Flask(__name__)

status = "SAFE"

@app.route("/")
def home():
    return "BoxCenter Cloud Server Running 🚀"

@app.route("/update", methods=["POST"])
def update():
    global status
    data = request.get_json()
    if data and "status" in data:
        status = data["status"]
    return jsonify({"ok": True})

@app.route("/status")
def get_status():
    return jsonify({"status": status})
