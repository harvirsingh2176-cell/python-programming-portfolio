# 🎯 Guess Duel – Number Guessing Game

A two-player, turn-based number guessing game developed using Python. The computer generates a secret random number between 1 and 100, and two players take turns guessing it. The first player to guess the correct number wins!

## ✨ Features

- **Two-Player Mode:** Enter the names of two players before starting.
- **Random Number Generation:** The computer generates a random number between 1 and 100.
- **Alternating Turns:** Players take turns entering their guesses.
- **Input Validation:** Handles non-numeric inputs using exception handling.
- **Automatic Winner Detection:** Identifies the winner based on whose turn it is when the correct number is guessed.

## 🛠️ Concepts Used

This project demonstrates the use of:

- Variables and data types
- User input and output
- Conditional statements (`if`, `elif`, `else`)
- Infinite loops (`while True`)
- Loop control (`break` and `continue`)
- Exception handling (`try-except`)
- Functions from Python modules
- Random number generation using `randint()`
- Modulus operator (`%`)

## ▶️ How to Run

**Requirements:** Python 3.x

1. Clone this repository or download the project.
2. Open a terminal in the project directory.
3. Run the following command:

```bash
python guess_duel.py
```

## 🎮 How to Play

1. Enter the names of both players.
2. The computer secretly generates a number between 1 and 100.
3. Players take turns entering their guesses.
4. The first player to guess the correct number wins.
5. The game announces the winner.

## 📸 Sample Output

```text
Enter The Name of Your name: Alex
Enter The Name of Your Friend's name: Sam

n = 45
n = 72
n = 38
n = 64

Sam Won!!
```

*Note: The sample output is illustrative; the actual winning turn depends on the randomly generated number.*

## 📚 Project Purpose

This project was developed as part of my Python programming learning journey to practise loops, conditional logic, input validation, exception handling, random number generation, and turn-based game logic.

---

**Language:** Python 3  
**Project Type:** Console-Based Two-Player Game  
**Status:** Completed
