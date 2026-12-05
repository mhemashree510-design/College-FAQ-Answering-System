from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
app = Flask(__name__)

data = pd.read_csv("faq_dataset.csv")

questions = data["Question"].tolist()
answers = data["Answer"].tolist()

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(questions)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    user_q = ""

    if request.method == "POST":
        user_q = request.form["question"]

        q_vector = vectorizer.transform([user_q])
        scores = cosine_similarity(q_vector, vectors)

        best = scores.argmax()
        score = scores[0][best]

        if score >= 0.25:
            answer = answers[best]
        else:
            answer = "Sorry, no relevant answer found. Please try another question."

    return render_template(
        "index.html",
        answer=answer,
        user_q=user_q
    )
# Generate category chart
def create_chart():
    counts = data["Category"].value_counts()

    plt.figure(figsize=(7, 4))
    counts.plot(kind="bar")
    plt.title("FAQ Category Distribution")
    plt.xlabel("Category")
    plt.ylabel("Number of Questions")
    plt.tight_layout()

    plt.savefig("static/category_chart.png")
    plt.close()
@app.route("/dashboard")
def dashboard():
    create_chart()
    total = len(data)

    return render_template(
        "dashboard.html",
        total=total
    )


if __name__ == "__main__":
    app.run(debug=True)
if __name__ == "__main__":
    app.run(debug=True)