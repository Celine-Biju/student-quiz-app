"""
DAY 1 — PYTHON WARM-UP EXERCISES
Goal: Refresh core Python fundamentals before building the Quiz App.
Try each exercise YOURSELF first (write your own function), then compare
with the solution below. Uncomment the test calls to check your work.

Time: ~30-40 minutes
"""

# ---------------------------------------------------------
# EXERCISE 1: List comprehension
# Task: Given a list of student marks, return only the marks >= 40 (passing)
# ---------------------------------------------------------
def passing_marks(marks):
    # YOUR TURN: try writing this with a list comprehension
    return [m for m in marks if m >= 40]


# ---------------------------------------------------------
# EXERCISE 2: Dictionary comprehension
# Task: Given a list of student names, create a dictionary
# mapping each name to the length of the name (fun trivia).
# ---------------------------------------------------------
def name_lengths(names):
    return {name: len(name) for name in names}


# ---------------------------------------------------------
# EXERCISE 3: Functions with default arguments
# Task: Calculate grade from a score, with a default passing threshold of 40
# ---------------------------------------------------------
def get_grade(score, pass_mark=40):
    if score < pass_mark:
        return "Fail"
    elif score >= 90:
        return "A+"
    elif score >= 75:
        return "A"
    elif score >= 60:
        return "B"
    else:
        return "C"


# ---------------------------------------------------------
# EXERCISE 4: File handling (read/write)
# Task: Save a list of quiz scores to a text file, then read them back
# ---------------------------------------------------------
def save_scores(scores, filename="scores.txt"):
    with open(filename, "w") as f:
        for name, score in scores.items():
            f.write(f"{name},{score}\n")

def load_scores(filename="scores.txt"):
    scores = {}
    with open(filename, "r") as f:
        for line in f:
            name, score = line.strip().split(",")
            scores[name] = int(score)
    return scores


# ---------------------------------------------------------
# EXERCISE 5: Working with JSON (this is what powers the Quiz App!)
# Task: Load quiz questions from a JSON file into a Python list of dicts
# ---------------------------------------------------------
import json

def load_questions(filename="questions.json"):
    with open(filename, "r") as f:
        return json.load(f)


# ---------------------------------------------------------
# TEST YOUR WORK — uncomment and run: python warmup_exercises.py
# ---------------------------------------------------------
if __name__ == "__main__":
    print(passing_marks([35, 42, 78, 39, 91]))
    print(name_lengths(["Celine", "Arjun", "Divya"]))
    print(get_grade(85))
    print(get_grade(30))

    save_scores({"Arjun": 92, "Divya": 67})
    print(load_scores())
