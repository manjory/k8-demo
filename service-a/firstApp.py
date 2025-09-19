# service-a/app.py
from flask import Flask, jsonify
import requests, os

app = Flask(__name__)
# Default to localhost so local dev works; in K8 we'll set SERVICE_B_HOST=service-b
SERVICE_B_HOST = os.environ.get("SERVICE_B_HOST", "localhost")
SERVICE_B_PORT = os.environ.get("SERVICE_B_PORT", "5002")

@app.route("/")
def root():
    return "service-a healthy"

@app.route("/call-b")
def call_b():
    url = f"http://{SERVICE_B_HOST}:{SERVICE_B_PORT}/process"
    try:
        resp = requests.get(url, timeout=5)
        return jsonify({"from_b": resp.json(), "status": resp.status_code})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
