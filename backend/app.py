from flask import Flask, request, jsonify
from chatbot.rule_based import get_rule_based_response

app = Flask(__name__)

@app.route("/")
def home():
    return "Backend is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"reply": "Please enter a message."})

    bot_reply = get_rule_based_response(user_message)

    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
