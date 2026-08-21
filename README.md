# Student Quiz App 🎓

A simple, extensible command-line quiz application built in Python — designed
for classroom use and as a foundation for future AI-powered learning tools.

## Features
- Loads questions dynamically from a JSON file (add questions without touching code)
- Randomizes question order each run
- Gives instant feedback with explanations for wrong answers
- Tracks and saves every student's score with a timestamp to `results.csv`

## Why this project
This started as a Python fundamentals refresher (functions, file I/O, JSON handling)
and is built to evolve into an AI-powered tutoring tool — the JSON-based question
format is the same pattern used later to feed content into a RAG (Retrieval-Augmented
Generation) chatbot.

## How to run
```bash
python quiz_app.py
```

## Files
| File | Purpose |
|---|---|
| `quiz_app.py` | Main application logic |
| `questions.json` | Question bank (editable, extensible) |
| `warmup_exercises.py` | Python fundamentals practice used to build this app |
| `results.csv` | Auto-generated student score log |

## Roadmap
- [ ] Add a Streamlit web interface
- [ ] Add topic-wise question filtering
- [ ] Connect to an LLM to auto-generate new questions from a textbook chapter
- [ ] Turn into a RAG-based AI tutor chatbot

---
*Built by Celine Biju C T — Computer Science Educator exploring Python & Generative AI.*
