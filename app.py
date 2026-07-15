from flask import Flask, render_template, request, jsonify
import random
from datetime import datetime

app = Flask(__name__)

# -------------------------------
# Home Page
# -------------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -------------------------------
# Journal Page
# -------------------------------
@app.route("/journal")
def journal():
    return render_template("journal.html")


# -------------------------------
# Profile Page
# -------------------------------
@app.route("/profile")
def profile():
    return render_template("profile.html")


# -------------------------------
# Growth Page
# -------------------------------
@app.route("/growth")
def growth():
    return render_template("growth.html")


# -------------------------------
# Daily Affirmations
# -------------------------------
affirmations = [
    "You are stronger than you think.",
    "Small progress is still progress.",
    "Your feelings are valid.",
    "Believe in your journey.",
    "You deserve peace and happiness.",
    "Every day is a fresh start.",
    "Your future is bright.",
    "You are capable of amazing things.",
    "Keep growing one step at a time.",
    "You matter more than you know."
]

missions = [
    "Drink 2 litres of water.",
    "Write three things you are grateful for.",
    "Take a 10-minute walk.",
    "Smile at yourself in the mirror.",
    "Read for 15 minutes.",
    "Listen to your favourite song.",
    "Spend time with family.",
    "Meditate for 5 minutes.",
    "Compliment someone today.",
    "Sleep before 11 PM."
]

@app.route("/get_affirmation")
def get_affirmation():
    return jsonify({
        "affirmation": random.choice(affirmations),
        "mission": random.choice(missions)
    })


# -------------------------------
# Save Journal
# -------------------------------
journal_entries = []

@app.route("/save_journal", methods=["POST"])
def save_journal():
    data = request.json

    entry = {
        "text": data.get("text", ""),
        "time": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    journal_entries.append(entry)

    return jsonify({
        "success": True,
        "message": "Journal saved successfully!"
    })


@app.route("/get_journals")
def get_journals():
    return jsonify(journal_entries)


# -------------------------------
# Mood Quotes
# -------------------------------
moods = {
    "happy": "Happiness grows when shared.",
    "sad": "It's okay to not be okay.",
    "calm": "Peace begins with a deep breath.",
    "angry": "Take a pause before reacting."
}

@app.route("/mood/<mood>")
def mood(mood):
    quote = moods.get(mood.lower(), "Have a beautiful day!")
    return jsonify({"quote": quote})


# ------------------------------- 
# Run App
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)