"""
DAY 1 — PRACTICE (write your own answers!)
No solutions here — write your own code below each task.
Run this file with: python practice.py
"""

# ---------------------------------------------------------
# EXERCISE 1: List comprehension
# Task: Given a list of student marks, return only the marks >= 40 (passing)
# Example: passing_marks([35, 42, 78, 39, 91]) should return [42, 78, 91]
# ---------------------------------------------------------
def passing_marks(marks):
    # single line code to return a list of student marks who pass
    # return [mark for mark in marks if mark >= 40]
    passing=[]
    for mark in marks:
        if mark >= 40: 
            passing.append(mark)
    return passing


# ---------------------------------------------------------
# EXERCISE 2: Dictionary comprehension
# Task: Given a list of student names, create a dictionary
# mapping each name to the length of the name.
# Example: name_lengths(["Celine", "Arjun"]) should return {"Celine": 6, "Arjun": 5}
# ---------------------------------------------------------
def name_lengths(names):
    # single line code to create a dictionary mapping each name to its length
    # return {name: len(name) for name in names}
    name_len_dict = {}
    for name in names:
        name_len_dict[name] = len(name) #Left side: name_len_dict[name] → this decides the KEY
    return name_len_dict

# ---------------------------------------------------------
# EXERCISE 3: Function with a default argument
# Task: Return "Fail" if score < pass_mark (default 40).
# Otherwise return "A+" for 90+, "A" for 75+, "B" for 60+, else "C".
# Example: get_grade(85) should return "A"
# ---------------------------------------------------------
def get_grade(score, pass_mark=40):
    # single line code to return the grade based on the score and pass_mark
    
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
# EXERCISE 4: File handling
# Task: Save a dictionary of {name: score} to a text file (one "name,score" per line),
# then write a second function to read it back into a dictionary.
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
# EXERCISE 5: JSON handling
# Task: Load quiz questions from a JSON file into a Python list of dicts.
# (Hint: you already saw this exact function in quiz_app.py!)
# ---------------------------------------------------------
import json

def load_questions(filename="questions.json"):
    with open(filename, "r") as f:
        return json.load(f)


# ---------------------------------------------------------
# TEST YOUR WORK — run: python practice.py
# ---------------------------------------------------------
if __name__ == "__main__":
    print("Exercise 1:", passing_marks([35, 42, 78, 39, 91]))
    print("Exercise 2:", name_lengths(["Celine", "Arjun", "Divya"]))
    print("Exercise 3:", get_grade(85), get_grade(30))

    save_scores({"Arjun": 92, "Divya": 67})
    print("Exercise 4:", load_scores())

    print("Exercise 5:", load_questions())
