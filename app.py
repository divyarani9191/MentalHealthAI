from flask import Flask, render_template, request, jsonify
import json
import random
import pickle

from detect_issue import detect_issue

app = Flask(__name__)

# load dataset
with open("responses.json", "r", encoding="utf-8") as file:
    dataset = json.load(file)

# load ML model
try:
    model = pickle.load(open("model.pkl", "rb"))
    vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
except:
    model = None
    vectorizer = None


# ---------------- ML Prediction ---------------- #

def ml_predict(user_message):

    if model is None:
        return None

    X = vectorizer.transform([user_message])

    # prediction probabilities
    probabilities = model.predict_proba(X)[0]

    confidence = max(probabilities)

    prediction = model.predict(X)[0]

    # confidence threshold
    if confidence < 0.40:
        return "general"

    return prediction


# ---------------- Dataset Response ---------------- #

def get_dataset_response(intent):

    responses = []

    for item in dataset:

        if item["emotion_category"] == intent:

            responses.append(item["conversation"][1]["content"])

    if responses:
        return random.choice(responses)

    return None


# ---------------- Fallback ---------------- #

def fallback_response():

    fallback = [
        "I'm here to listen 🌿 Can you tell me more about what you're feeling?",
        "That sounds important. What has been on your mind lately?",
        "Thank you for sharing that with me 🌸 Would you like to talk more about it?"
    ]

    return random.choice(fallback)


# ---------------- Routes ---------------- #

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data["message"].strip().lower()

    # ---------------- Greeting Handling ---------------- #

    greetings = [
        "hi",
        "hello",
        "hey",
        "hii",
        "good morning",
        "good evening"
    ]

    if user_message in greetings:

        return jsonify({
            "reply": "Hello 🌿 How are you feeling today?"
        })

    # ---------------- ML Prediction ---------------- #

    intent = ml_predict(user_message)

    # ---------------- Keyword Backup ---------------- #

    if intent is None or intent == "general":

        intent = detect_issue(user_message)

    # ---------------- Dataset Reply ---------------- #

    reply = get_dataset_response(intent)

    # ---------------- Final Fallback ---------------- #

    if reply is None:

        reply = fallback_response()

    return jsonify({"reply": reply})


# ---------------- Run App ---------------- #

if __name__ == "__main__":
    app.run(debug=True)