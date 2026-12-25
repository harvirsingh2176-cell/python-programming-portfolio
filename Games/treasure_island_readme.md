# 🏝️ Treasure Island Quiz

A terminal-based **Maths and Science quiz game** developed using Python. Test your knowledge by choosing a subject, answering questions, and receiving a score with performance-based feedback.

The game features answer normalisation, multiple accepted answers, subject selection, and a replay option.

## ✨ Features

- **Two Quiz Categories:** Choose between Mathematics and Science.
- **Multiple Questions:** Each subject contains 8 questions.
- **Flexible Answer Matching:** Accepts different representations of mathematically equivalent answers.
- **Answer Normalisation:** Automatically handles differences in spaces, letter cases, multiplication symbols (`*`), percentage signs (`%`), and certain mathematical notations.
- **Automatic Scoring:** Tracks correct answers and calculates the final score.
- **Performance Evaluation:** Provides feedback based on the final percentage.
- **Replay Option:** Play another round without restarting the program.
- **Input Validation:** Ensures that the selected subject is valid.

## 🛠️ Concepts Used

This project demonstrates the use of:

- Variables and data types
- Lists, dictionaries, and tuples
- Functions and modular programming
- Conditional statements (`if`, `elif`, `else`)
- Loops (`for` and `while`)
- String manipulation and methods
- List comprehensions
- Sets and membership operators
- Enumerate (`enumerate()`)
- Type hints
- Docstrings
- Main guard (`if __name__ == "__main__":`)
- Answer validation and normalisation

## ▶️ How to Run

**Requirements:** Python 3.9 or later

1. Clone this repository or download the project.
2. Open a terminal in the project directory.
3. Execute the following command:

```bash
python treasure_island.py
```

## 🎮 How to Play

1. Enter your name.
2. Press Enter to begin.
3. Select your preferred subject:
   - `1` for Mathematics
   - `2` for Science
4. Answer all 8 questions.
5. View your final score and performance feedback.
6. Choose whether to play again.

## 🏆 Grading System

| Score Percentage | Feedback |
|---|---|
| 75% – 100% | Excellent! |
| 50% – 74% | Good |
| Below 50% | Try again! |

## 🧮 Answer Normalisation

One of the interesting features of this project is its answer-normalisation mechanism.

Instead of relying on a single exact answer, the program can accept multiple representations of the same answer.

**Example:**

For the question `What is sin(2x)?`, the following answers are accepted:

- `2sin(x)cos(x)`
- `2sinxcosx`
- `2cos(x)sin(x)`
- `2cosxsinx`

The `normalize()` function removes selected formatting differences before comparing the user's response with the accepted answers.

This makes the quiz more flexible and user-friendly.

## 📸 Sample Output

```text
Your name: Alex

===== TREASURE ISLAND =====
Press Enter to start:

1. Maths
2. Science
Choose a subject: 1

1. What is the square root of 49?
Your answer: 7
Correct!

2. A stock first falls 90%, then falls another 80% of its new value.
What is the total percentage fall?
Your answer: 98
Correct!

...

** GAME END **
Alex, your Maths score: 7/8 - Excellent!

Play again? (y/n):
```

## 📚 Project Purpose

Developed as part of my Python programming learning journey to explore structured programming, data organisation, reusable functions, string processing, input validation, and basic quiz-game logic.

---

**Language:** Python 3  
**Project Type:** Terminal-Based Quiz Game  
**Categories:** Mathematics & Science  
**Status:** Completed