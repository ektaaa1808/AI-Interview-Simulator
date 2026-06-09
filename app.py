from flask import Flask, render_template, request
from questions import questions
import random

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/interview", methods=["GET", "POST"])
def interview():

    if request.method == "POST":

        answer = request.form["answer"]

        words = len(answer.split())

        confidence = min(words, 100)

        communication = min(int(words * 1.2), 100)

        return render_template(
            "result.html",
            confidence=confidence,
            communication=communication,
            words=words
        )

    question = random.choice(questions)

    return render_template(
        "interview.html",
        question=question
    )

if __name__ == "__main__":
    app.run(debug=True)