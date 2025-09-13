import requests
from flask import Flask, jsonify

app = Flask(__name__)

ALLFIELDS_URL = "https://pael-tie-site.vercel.app/api/telemetry/allfields"

@app.route("/allfields", methods=["GET"])
def allfields():
    try:
        resp = requests.get(ALLFIELDS_URL, timeout=5)
        resp.raise_for_status()
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000)