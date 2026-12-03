import os
from flask import Flask, jsonify, request
from checks import check_transactions

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = int(os.environ.get("MAX_CONTENT_LENGTH", str(5 * 1024 * 1024)))
PORT = int(os.environ.get("PORT", "8080"))


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/check")
def check():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or "items" not in payload:
        return jsonify({"error": "Missing required JSON field: items"}), 400
    items = payload["items"]
    if not isinstance(items, str):
        return jsonify({"error": "Field 'items' must be a comma-separated string"}), 400
    transactions = [part.strip() for part in items.split(",") if part.strip()]
    return jsonify({"results": check_transactions(transactions), "total_checked": len(transactions)})


@app.errorhandler(413)
def request_too_large(_error):
    return jsonify({"error": "Request body is too large"}), 413


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
