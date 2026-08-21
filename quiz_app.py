"""
QUIZ APP — A simple, extensible CLI quiz tool for students.

Why this project matters:
- Loads questions from an external JSON file (so YOU or students can add
  questions without touching code) — this is the same pattern used in
  real-world apps and in RAG systems later in your roadmap.
- Tracks and saves scores to a file.
- Clean, teachable code: easy to explain in an interview or to students.

Run it: python quiz_app.py
"""

import json
import random
from datetime import datetime


def load_questions(filename="questions.json"):
    with open(filename, "r") as f:
        return json.load(f)


def ask_question(q, number):
    print(f"\nQ{number}. {q['question']}")
    options = q["options"]
    for i, opt in enumerate(options, start=1):
        print(f"   {i}. {opt}")

    while True:
        choice = input("Your answer (1-4): ").strip()
        if choice in ["1", "2", "3", "4"]:
            selected = options[int(choice) - 1]
            break
        print("Please enter a number between 1 and 4.")

    if selected == q["answer"]:
        print("✅ Correct!")
        return True
    else:
        print(f"❌ Incorrect. Correct answer: {q['answer']}")
        print(f"   Why: {q['explanation']}")
        return False


def run_quiz(shuffle=True):
    questions = load_questions()
    if shuffle:
        random.shuffle(questions)

    name = input("Enter your name: ").strip()
    print(f"\nHi {name}! Let's begin the quiz ({len(questions)} questions).\n")

    score = 0
    for i, q in enumerate(questions, start=1):
        if ask_question(q, i):
            score += 1

    percentage = round((score / len(questions)) * 100, 1)
    print(f"\n--- RESULT ---")
    print(f"{name}, you scored {score}/{len(questions)} ({percentage}%)")

    save_result(name, score, len(questions), percentage)


def save_result(name, score, total, percentage, filename="results.csv"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    try:
        with open(filename, "a") as f:
            f.write(f"{timestamp},{name},{score},{total},{percentage}\n")
    except FileNotFoundError:
        with open(filename, "w") as f:
            f.write("timestamp,name,score,total,percentage\n")
            f.write(f"{timestamp},{name},{score},{total},{percentage}\n")
    print(f"(Result saved to {filename})")


if __name__ == "__main__":
    run_quiz()
