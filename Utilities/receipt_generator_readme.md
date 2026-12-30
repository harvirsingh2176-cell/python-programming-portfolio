# 🧾 Python Receipt Generator

A command-line receipt generator built using Python. This program allows users to enter product details, calculate individual prices and generate a receipt in a formatted text file.

## ✨ Features

- **Product Entry:** Enter product names, quantities and rates.
- **Automatic Calculation:** Calculates the total price of each product.
- **Grand Total:** Automatically calculates the final bill amount.
- **Decimal Arithmetic:** Uses Python's `decimal` module for more reliable financial calculations.
- **Input Validation:** Handles invalid numerical inputs and prevents zero or negative quantities and rates.
- **Separate Receipt Files:** Generates a new timestamp-based text file for each receipt.
- **Automatic Directory Creation:** Stores generated receipts in a dedicated folder.
- **Formatted Output:** Displays receipt information in a structured tabular format.
- **Empty Input Detection:** Press Enter without entering a product name to finish the receipt.

## 🛠️ Technologies Used

- Python 3
- `decimal`
- `datetime`
- `os`

## 📂 Project Structure

```text
Python-Receipt-Generator/
│
├── receipt_generator.py
├── README.md
├── .gitignore
│
└── receipts_txt_files/
    └── Generated receipt files (.txt)
```

## ▶️ How to Run

1. Make sure Python 3 is installed on your computer.
2. Clone or download this repository.
3. Open the project directory in your terminal.
4. Run the following command:

```bash
python receipt_generator.py
```

## 💻 Example

**Input:**

```text
Name of Product:
Notebook

Quantity of Notebook:
2

Rate of Notebook:
50

Name of Product:
Pen

Quantity of Pen:
5

Rate of Pen:
10

Name of Product:
```

**Generated Receipt:**

```text
Product              Rate    Quantity       Total
Notebook            50.00        2.00      100.00
Pen                 10.00        5.00       50.00

Grand Total:                              150.00
```

*Example output is illustrative.*

## 📚 Python Concepts Practised

This project helped me practise and apply:

- Variables and data types
- Conditional statements
- `while` loops and nested loops
- Functions
- Exception handling (`try` and `except`)
- File handling and file modes (`x`, `a`, `r`)
- Working with directories using the `os` module
- Date and time formatting using `datetime`
- Decimal arithmetic
- String formatting using f-strings

## 🚀 Future Improvements

- Customer name and contact details
- Automatic receipt numbering
- Currency symbol and tax calculations
- Product discounts
- Better handling of long product names
- Option to export receipts as PDF files
- A graphical user interface using Tkinter

## 👨‍💻 Author

Developed as a practical Python programming project to strengthen my understanding of file handling, input validation, exception handling and real-world application development.

---

**If you find this project useful, feel free to explore the code!**
