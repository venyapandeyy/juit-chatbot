from flask import Flask, request, jsonify
from flask_cors import CORS

import pickle
import json
import random


# Create Flask application
app = Flask(__name__)

# Allow our website to communicate with Python
CORS(app)


# --------------------------------
# Load trained ML model
# --------------------------------

with open("chatbot_model.pkl", "rb") as file:
    model = pickle.load(file)


# Load TF-IDF vectorizer
with open("vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)


# Load our JUIT knowledge base
with open("intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)


# --------------------------------
# Create dictionary of responses
# --------------------------------

responses = {}

for intent in data["intents"]:
    responses[intent["tag"]] = intent["responses"]


# --------------------------------
# Chat API
# --------------------------------

@app.route("/chat", methods=["POST"])
def chat():

    # Get question from website
    user_message = request.json["message"]

    # Convert question into TF-IDF features
    message_vector = vectorizer.transform([user_message])

    # Predict intent
    predicted_intent = model.predict(message_vector)[0]

    # Get probability/confidence
    probabilities = model.predict_proba(message_vector)[0]

    confidence = max(probabilities)
    print("User question:", user_message)
    print("Predicted intent:", predicted_intent)
    print("Confidence:", confidence)

    # If confidence is too low
    if confidence < 0.25:

        answer = (
            "I'm not confident that I understand that question yet. "
            "Please try asking about academics, exams, hostel, library, "
            "campus or JUIT."
        )

    else:

        # Get response for predicted intent
        answer = random.choice(
            responses[predicted_intent]
        )


    # Send result back to website
    return jsonify({
        "answer": answer,
        "intent": predicted_intent,
        "confidence": round(float(confidence) * 100, 2)
    })


# --------------------------------
# Start server
# --------------------------------

if __name__ == "__main__":
    app.run(debug=True)