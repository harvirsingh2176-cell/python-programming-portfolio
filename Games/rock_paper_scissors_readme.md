# 🪨 Rock Paper Scissors

A console-based **Rock Paper Scissors game** developed using Python. Play against the computer, which randomly selects its moves in each round. The game tracks both scores and announces the final winner.

## ✨ Features

- **Player Name:** Enter your name before starting the game.
- **Custom Rounds:** Choose how many rounds you want to play.
- **Random Computer Moves:** The computer randomly selects Rock, Paper, or Scissors.
- **Score Tracking:** Keeps track of the player's and computer's scores.
- **Input Validation:** Handles invalid round numbers and restricts moves to valid choices.
- **Final Scoreboard:** Displays the scores and declares the overall winner.

## 🛠️ Concepts Used

This project demonstrates the use of:

- Variables and data types
- Lists and list methods
- Conditional statements (`if`, `elif`, `else`)
- Loops (`for` and `while`)
- Functions and function calls
- User input and output
- Exception handling (`try-except`)
- Python's `random` module
- Built-in functions (`sum()` and `exit()`)

## ▶️ How to Run

**Requirements:** Python 3.x

1. Clone this repository or download the project.
2. Open a terminal in the project directory.
3. Run the following command:

```bash
python rock_paper_scissors.py
```

## 🎮 Game Rules

| Your Move | Opponent's Move | Result |
|---|---|---|
| Rock | Scissors | You Win |
| Paper | Rock | You Win |
| Scissors | Paper | You Win |
| Same Move | Same Move | Tie |

The computer wins when the opposite combinations occur.

## 📸 Sample Output

```text
---ROCK PAPER SCISSORS---
Your name: Alex
Rounds you want to play: 3

Enter Your Move: rock
Bot Move: scissors
Alex Point:1

Enter Your Move: paper
Bot Move: scissors
Bot Point:1

Enter Your Move: rock
Bot Move: rock
Tie

Game Over

---Score Board---
Alex Score: 1
Bot Score: 1

Tie
```

## 📚 Project Purpose

This project was developed as part of my Python programming learning journey to practise functions, loops, conditional logic, exception handling, and randomisation through a simple interactive game.

---

**Language:** Python 3  
**Project Type:** Console-Based Game  
**Status:** Completed