from __future__ import annotations

import webbrowser
from threading import Timer
from flask import Flask, jsonify, render_template, request

from passguard import analyze_password, generate_passphrase
from breach_checker import check_password_breach

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # Passwords are small; reject oversized requests.


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/analyze")
def analyze():
    payload = request.get_json(silent=True) or {}
    password = payload.get("password")
    if not isinstance(password, str):
        return jsonify({"error": "Please provide a password as text."}), 400
    if len(password) > 1024:
        return jsonify({"error": "Password is too long to analyze."}), 400
    # The password is analyzed in memory only; it is never logged or stored.
    return jsonify(analyze_password(password))


@app.post("/api/breach-check")
def breach_check():
    payload = request.get_json(silent=True) or {}
    password = payload.get("password")
    if not isinstance(password, str) or not password:
        return jsonify({"error": "Enter a password before checking."}), 400
    if len(password) > 1024:
        return jsonify({"error": "Password is too long to check."}), 400
    try:
        result = check_password_breach(password)
        return jsonify(result)
    except Exception:
        app.logger.exception("Breach lookup failed")
        return jsonify({
            "status": "unavailable",
            "message": "The breach service could not be reached. Try again later."
        }), 503


@app.post("/api/passphrase")
def passphrase():
    payload = request.get_json(silent=True) or {}
    try:
        count = int(payload.get("words", 4))
    except (TypeError, ValueError):
        return jsonify({"error": "Word count must be a number."}), 400
    if count < 3 or count > 8:
        return jsonify({"error": "Choose between 3 and 8 words."}), 400
    return jsonify({"passphrase": generate_passphrase(count)})


def main():
    url = "http://127.0.0.1:5000"
    Timer(1.0, lambda: webbrowser.open(url)).start()
    print("PassGuard is running locally at", url)
    print("Press Ctrl+C to stop. Passwords are not stored by this app.")
    app.run(host="127.0.0.1", port=5000, debug=False)


if __name__ == "__main__":
    main()
