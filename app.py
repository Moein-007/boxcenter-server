from flask import Flask, request, jsonify
import mysql.connector
import uuid

app = Flask(__name__)

# اتصال به دیتابیس
db = mysql.connector.connect(
    host="py.main-dns-cloud.xyz",
    user="mohamm12_admin",
    password="s5T[i%aEB06gv6[A",
    database="mohamm12_iot",
    port=3306
)

# وضعیت دستگاه نمونه
device_status = "SAFE"


# ---------------- LOGIN ----------------
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    national_id = data.get("national_id")
    password = data.get("password")

    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM users WHERE national_id=%s AND password=%s",
        (national_id, password),
    )
    user = cursor.fetchone()

    if not user:
        return jsonify({"error": "invalid credentials"}), 401

    token = str(uuid.uuid4())

    cursor.execute(
        "UPDATE users SET token=%s WHERE id=%s",
        (token, user["id"]),
    )
    db.commit()

    return jsonify({"token": token})


# ----------- AUTH DECORATOR ------------
def check_token(req):
    token = req.headers.get("Authorization")
    if not token:
        return None

    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE token=%s", (token,))
    return cursor.fetchone()


# -------------- UPDATE -----------------
@app.route("/update", methods=["POST"])
def update():
    user = check_token(request)
    if not user:
        return jsonify({"error": "unauthorized"}), 403

    global device_status
    data = request.json

    if "status" in data:
        device_status = data["status"]

    return jsonify({"ok": True})


# -------------- STATUS -----------------
@app.route("/status")
def status():
    user = check_token(request)
    if not user:
        return jsonify({"error": "unauthorized"}), 403

    return jsonify({"status": device_status})


@app.route("/")
def home():
    return "BoxCenter Cloud Running 🚀"
