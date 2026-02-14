from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)

# وضعیت دستگاه نمونه
device_status = "SAFE"

# توکن ادمین موقت
ADMIN_TOKEN = None


# ---------------- LOGIN ----------------
@app.route("/login", methods=["POST"])
def login():
    global ADMIN_TOKEN

    data = request.json
    national_id = data.get("national_id")
    password = data.get("password")

    # لاگین ساده ادمین
    if national_id == "admin" and password == "admin":
        ADMIN_TOKEN = str(uuid.uuid4())
        return jsonify({"token": ADMIN_TOKEN})

    return jsonify({"error": "invalid credentials"}), 401


# ----------- AUTH CHECK ------------
def check_token(req):
    token = req.headers.get("Authorization")
    if token == ADMIN_TOKEN:
        return True
    return False


# -------------- UPDATE -----------------
@app.route("/update", methods=["POST"])
def update():
    if not check_token(request):
        return jsonify({"error": "unauthorized"}), 403

    global device_status
    data = request.json

    if "status" in data:
        device_status = data["status"]

    return jsonify({"ok": True})


# -------------- STATUS -----------------
@app.route("/status")
def status():
    if not check_token(request):
        return jsonify({"error": "unauthorized"}), 403

    return jsonify({"status": device_status})


@app.route("/")
def home():
    return "BoxCenter Cloud Running 🚀"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
