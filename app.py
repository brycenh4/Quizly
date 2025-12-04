from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# Store completed quizzes and favorites in memory
completed_quizzes = []
favorite_quizzes = []

# Quiz data
quizzes = {
    "Spirit Animal Quiz": {
        "questions": [
            {"q": "What environment do you prefer?", "options": ["Forest", "Ocean", "Mountains", "Desert"]},
            {"q": "What trait describes you best?", "options": ["Loyal", "Independent", "Playful", "Wise"]}
        ]
    },
    "What Brand of Car You Should Drive": {
        "questions": [
            {"q": "What’s your driving style?", "options": ["Fast", "Safe", "Luxury", "Adventurous"]},
            {"q": "What’s most important in a car?", "options": ["Speed", "Reliability", "Comfort", "Durability"]}
        ]
    }
}

@app.route("/")
def dashboard():
    return render_template("dashboard.html", quizzes=completed_quizzes)

@app.route("/quiz_form", methods=["GET", "POST"])
def quiz_form():
    if request.method == "POST":
        name = request.form.get("name")
        quiz_type = request.form.get("quiz_type")
        return redirect(url_for("quiz_page", quiz_type=quiz_type, name=name))
    return render_template("quiz_form.html", quizzes=quizzes.keys())

@app.route("/quiz/<quiz_type>/<name>", methods=["GET", "POST"])
def quiz_page(quiz_type, name):
    quiz = quizzes.get(quiz_type)
    if not quiz:
        return "Quiz not found", 404

    if request.method == "POST":
        answers = {}
        for i, q in enumerate(quiz["questions"]):
            answers[q["q"]] = request.form.get(f"q{i}")
        result = {"name": name, "quiz": quiz_type, "answers": answers}
        completed_quizzes.append(result)
        return redirect(url_for("dashboard"))

    return render_template("quiz_page.html", quiz=quiz, quiz_type=quiz_type, name=name)

@app.route("/favorites", methods=["GET", "POST"])
def favorites():
    if request.method == "POST":
        fav = request.form.get("favorite")
        if fav:
            favorite_quizzes.append(fav)
    return render_template("favorites.html", favorites=favorite_quizzes)

if __name__ == "__main__":
    app.run(debug=True)
