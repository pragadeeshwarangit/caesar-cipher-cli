````markdown
# 🔐 Caesar Cipher CLI

A simple Python command-line tool for encrypting and decrypting messages using the Caesar Cipher, with an additional brute-force mode for testing all possible shifts.

## 🚀 Features

- 🔒 Encrypt messages using a custom shift
- 🔓 Decrypt encrypted messages
- 🕵️ Brute-force mode to try all 26 possible shifts
- 🔄 Supports continuous CLI interaction
- 🔤 Preserves uppercase and lowercase characters
- 📝 Preserves spaces, numbers, and special characters
- 🛡️ Handles invalid shift input

## 🧠 How It Works

The Caesar Cipher is a classical substitution cipher where each letter is shifted by a fixed number of positions in the alphabet.

For example, with a shift of `3`:

```text
A → D
B → E
C → F
...
X → A
Y → B
Z → C
````

### Example

```text
Input:  Hello World
Shift:  3

Encrypted: Khoor Zruog
```

The same shift can then be used to decrypt the message back to its original form.

## 🕵️ Brute-Force Mode

If the shift is unknown, the program can try every possible shift from `0` to `25`.

Example:

```text
Encrypted message: Khoor Zruog

Shift 0: Khoor Zruog
Shift 1: Jgnnq Yqtnf
Shift 2: Ifmmp Xpsme
Shift 3: Hello World
...
```

This demonstrates why the Caesar Cipher is not considered secure for modern cryptographic applications.

## 🛠️ Technologies Used

* Python 3
* Python Standard Library
* Command Line Interface (CLI)

## ▶️ How to Run

Make sure Python 3 is installed.

Clone the repository:

```bash
git clone https://github.com/pragadeeshwarangit/caesar-cipher-cli.git
```

Navigate into the project:

```bash
cd caesar-cipher-cli
```

Run the program:

```bash
python caesar_cipher.py
```

## 📌 Project Purpose

This project was built to practice:

* Python functions
* Loops and conditional statements
* String manipulation
* Character encoding using `ord()` and `chr()`
* Input validation
* Basic cryptography concepts
* CLI application development

## ⚠️ Disclaimer

The Caesar Cipher is an educational cryptographic technique and should not be used to protect sensitive information.

## 👨‍💻 Author

**Pragadeeshwaran**

Built as my first Python CLI project.
