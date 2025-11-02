from flask import Flask, render_template, request
import requests
import os
from dotenv import load_dotenv

load_dotenv()  # فقط برای توسعه محلی؛ در Render از متغیر محیطی استفاده میشه

app = Flask(__name__)

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    order_type = request.form.get("order_type")
    amount = request.form.get("amount")

    message = (
        f"📦 سفارش جدید:\n"
        f"👤 نام: {name}\n"
        f"💱 نوع سفارش: {order_type}\n"
        f"💰 مقدار: {amount}"
    )

    # ارسال پیام به ادمین در تلگرام
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = {"chat_id": ADMIN_CHAT_ID, "text": message}
    requests.post(url, data=data)

    return render_template("success.html", name=name)
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
