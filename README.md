# 🔐 Caesar Cipher — Day 8 Project (100 Days of Code - Python)

This is a classic **Caesar Cipher encryption/decryption** tool built in Python, as part of the #100DaysOfCode challenge (Day 8).

It allows you to encode and decode messages by shifting each letter by a specified number of positions in the alphabet. The project now gracefully handles spaces and punctuation.

---

## 🧠 What I Learned
- Creating and using **functions**
- Using `.isalpha()` to safely handle non-alphabetic characters
- Performing **modular arithmetic** with `%` to wrap around the alphabet
- Writing **clean loops** and working with **user input**
- Practicing **code readability** and **reusability**

---

## ⚙️ How It Works

1. User is prompted to:
   - Choose to `encode` or `decode`
   - Enter a message (letters, spaces, punctuation allowed)
   - Provide a shift number (e.g. 5)

2. Based on the direction (`encode` or `decode`), the program:
   - Loops through each character
   - Shifts alphabetic characters only
   - Leaves spaces and punctuation untouched

---

## 🧪 Example

# 🔐 Caesar Cipher — Day 8 Project (100 Days of Code - Python)

This is a classic **Caesar Cipher encryption/decryption** tool built in Python, as part of the #100DaysOfCode challenge (Day 8).

It allows you to encode and decode messages by shifting each letter by a specified number of positions in the alphabet. The project now gracefully handles spaces and punctuation.

---

## 🧠 What I Learned
- Creating and using **functions**
- Using `.isalpha()` to safely handle non-alphabetic characters
- Performing **modular arithmetic** with `%` to wrap around the alphabet
- Writing **clean loops** and working with **user input**
- Practicing **code readability** and **reusability**

---

## ⚙️ How It Works

1. User is prompted to:
   - Choose to `encode` or `decode`
   - Enter a message (letters, spaces, punctuation allowed)
   - Provide a shift number (e.g. 5)

2. Based on the direction (`encode` or `decode`), the program:
   - Loops through each character
   - Shifts alphabetic characters only
   - Leaves spaces and punctuation untouched

---

## 🧪 Example

Direction: encode
Message: hello world!
Shift: 5

Output: mjqqt btwqi!


Direction: decode
Message: mjqqt btwqi!
Shift: 5

Output: hello world!


---

## 🔍 Tech Used
- Python 3.x
- String manipulation
- Custom functions
- While loops & conditionals

---

## 🚀 How to Run

```bash
python caesar_cipher.py

Make sure Python is installed and you’re running this in a terminal or IDE like VS Code or PyCharm.