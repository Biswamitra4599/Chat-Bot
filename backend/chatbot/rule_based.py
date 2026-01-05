import json
import random
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTENTS_PATH = os.path.join(BASE_DIR, "..", "data", "intents.json")

with open(INTENTS_PATH, "r") as file:
    intents = json.load(file)

def get_rule_based_response(user_message: str) -> str:
    user_message = user_message.lower()

    for intent in intents["intents"]:
        for pattern in intent["patterns"]:
            if pattern in user_message:
                return random.choice(intent["responses"])

    return "Sorry, I didn't understand that."
