# service-b/app.py
from flask import Flask, request, jsonify
import time

app = Flask(__name__)

@app.route("/process")
def process():
    mode = request.args.get("mode", "ok")
    if mode == "error":
        raise RuntimeError("Intentional error from service-b!")
    if mode == "sleep":
        time.sleep(10)
        return jsonify({"status":"slept", "duration":10})
    if mode == "mem":
        big = "x" * 50_000_000  # ~50MB
        return jsonify({"len": len(big)})
    return jsonify({"status":"ok","service":"b"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
