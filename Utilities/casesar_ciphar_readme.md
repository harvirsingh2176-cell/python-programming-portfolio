# 🔐 Caesar Cipher – Python

A simple, menu-driven Caesar Cipher program developed using Python. It allows users to encrypt and decrypt messages by shifting alphabetic characters by two positions in the English alphabet.

The program uses ASCII values to perform character shifting and handles alphabet wrapping for `Y`, `Z`, `y`, and `z`.

## 📌 Features

- **Message Encryption:** Shifts each alphabetic character forward by two positions.
- **Message Decryption:** Reverses the encryption and restores the original message.
- **Alphabet Wrapping:** Handles the end of the alphabet correctly.
  - `Y` → `A`
  - `Z` → `B`
  - `y` → `a`
  - `z` → `b`
- **Case Preservation:** Maintains uppercase and lowercase letters.
- **Special Character Handling:** Preserves spaces, numbers, and punctuation.
- **Interactive Menu:** Allows users to choose between encryption, decryption, and exiting the program.
- **Input Validation:** Handles invalid menu inputs using exception handling.

## 🛠️ Technologies Used

- Python 3
- Built-in Python functions and operators
- ASCII character encoding

## 🧠 Python Concepts Practised

This project helped me practise the following Python concepts:

- Variables and data types
- Functions and function calls
- Lists and list operations
- Conditional statements (`if`, `elif`, `else`)
- `while` loops
- String manipulation
- ASCII conversion using `ord()` and `chr()`
- List-to-string conversion using `join()`
- Exception handling (`try`, `except`)
- Loop control statements (`break`, `continue`)

## ⚙️ How It Works

The program uses the `ord()` function to convert characters into their numerical Unicode code points.

It then shifts alphabetic characters by two positions and uses `chr()` to convert the resulting values back into characters.

For example:

| Original | Encrypted |
|---|---|
| A | C |
| B | D |
| H | J |
| X | Z |
| Y | A |
| Z | B |
| a | c |
| y | a |
| z | b |

During decryption, the program reverses the shift to recover the original message.

## ▶️ How to Run

1. Make sure Python 3 is installed on your computer.
2. Download or clone this repository.
3. Open the project folder in your terminal.
4. Execute the following command:

```bash
python caesar_cipher.py
```

## 🎯 Example Execution

```text
Enter your message:
Hello, World! 123

1. Encrypt the Message.
2. Decrypt the Message
3. Exit

Choose: 1

Jgnnq, Yqtnf! 123
```

Decryption:

```text
Enter your message:
Jgnnq, Yqtnf! 123

1. Encrypt the Message.
2. Decrypt the Message
3. Exit

Choose: 2

Hello, World! 123
```

## 📚 Purpose of the Project

This project was developed as a Python programming practice project to understand the fundamentals of classical cryptography and character manipulation.

It provided practical experience in working with ASCII values, conditional logic, loops, functions, and string operations.

## 🚀 Future Improvements

- Allow users to select a custom shifting key.
- Replace manual alphabet wrapping conditions with modulo arithmetic.
- Improve function reusability by passing messages as function arguments.
- Add support for more encryption techniques.

---

**Developed as a personal Python learning project.**