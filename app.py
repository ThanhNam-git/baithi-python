"""Ung dung Flask don gian - deploy len Render bang GitHub Actions (deploy hook)."""
import platform
from datetime import datetime

from flask import Flask, jsonify

app = Flask(__name__)
VERSION = "v1.0"  # doi so nay roi push de kiem tra CI/CD


@app.route("/")
def home():
    return f"""
    <h1>Xin chào từ Python Flask!</h1>
    <p>Phiên bản: <b>{VERSION}</b></p>
    <p>Python: {platform.python_version()}</p>
    <p>Giờ server: {datetime.now():%d/%m/%Y %H:%M:%S}</p>
    """


@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
