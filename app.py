from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allows your GitHub Pages frontend to connect


def get_reply(message):
    msg = message.lower().strip()

    # IPL / Cricket
    if "ipl" in msg:
        return "🏏 IPL is the biggest T20 cricket league in the world! Teams like CSK, MI, RCB, and KKR battle it out every season. Who's your favourite team?"

    # Greeting
    if "hello" in msg or "hi" in msg:
        return "👋 Hey there! I'm your AI assistant. How can I help you today?"

    # General intelligent fallback
    return f"🤖 You said: \"{message}\" — That's interesting! I'm still learning, but I'm here to help. Ask me about IPL or anything else!"


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"error": "Send JSON with a 'message' field."}), 400

    user_message = data["message"].strip()

    if not user_message:
        return jsonify({"error": "Message cannot be empty."}), 400

    return jsonify({"reply": get_reply(user_message)})


@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "Backend is running ✅"})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
