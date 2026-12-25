# 🎮 Hangman Game (Python)

A simple, console-based Hangman game developed using Python. The player has to guess a randomly selected word, one letter at a time, before running out of attempts.

## 📌 Features

- **Two Difficulty Levels**
  - Easy Mode: Selects words from a collection of common, simple words.
  - Hard Mode: Selects longer and more challenging words.
- **Random Word Selection:** Each round selects a random word.
- **Masked Word Display:** Displays underscores for letters that haven't been guessed.
- **Letter Validation:** Accepts only a single alphabetic character.
- **Duplicate Guess Prevention:** Prevents the player from guessing the same letter multiple times.
- **Attempt Counter:** Provides six attempts to guess the word.
- **Hangman Graphics:** Displays a progressively drawn Hangman figure after incorrect guesses.
- **Win/Loss Detection:** Automatically determines whether the player has guessed the word or exhausted all attempts.

## 🛠️ Technologies Used

- Python 3
- `random` module

## 🧠 Python Concepts Practised

This project helped me practise and strengthen the following Python concepts:

- Variables and data types
- Lists and list operations
- Conditional statements (`if`, `elif`, `else`)
- Loops (`while`, `for`)
- Functions and function calls
- String methods (`lower()`, `isalpha()`)
- List membership and iteration
- User input and input validation
- Exception handling (`try`, `except`)
- Built-in functions (`all()`, `len()`)
- Random selection using `random.choice()`

## ▶️ How to Run

1. Make sure Python 3 is installed on your computer.
2. Download or clone this repository.
3. Open the project folder in your terminal.
4. Run the following command:

```bash
python hangman.py
```

## 🎯 How to Play

1. Select a difficulty level:
   - `1` for Easy
   - `2` for Hard
2. A random word will be selected.
3. Guess one letter at a time.
4. Correct guesses reveal the corresponding letters.
5. Incorrect guesses reduce your remaining attempts and add a part to the Hangman drawing.
6. Guess the complete word before all six attempts are used.

## 📚 Purpose of the Project

This project was developed as a Python programming practice project to apply fundamental programming concepts in a practical application.

It helped me understand how to combine functions, loops, conditional logic, lists, random selection, and input validation to build an interactive console-based game.

## 🚀 Future Improvements

- Add a replay option.
- Display the number of unique letters remaining.
- Add more word categories.
- Improve the game interface.
- Implement a scoring system.

---

**Developed as a personal Python learning project.**
