# Python Password Generator

A secure command-line Password Generator built with Python. This application generates strong random passwords using cryptographically secure methods and evaluates password strength using entropy calculations.

## Features

* Generate secure random passwords
* Customizable password length (8–128 characters)
* Uses Python's `secrets` module for cryptographic security
* Password strength analysis based on entropy
* Simple and user-friendly command-line interface
* Input validation for password length

## Technologies Used

* Python 3
* `secrets` module
* `string` module
* `math` module

## How to Run

1. Clone this repository:

```bash
git clone https://github.com/your-username/python-password-generator.git
```

2. Navigate to the project folder:

```bash
cd python-password-generator
```

3. Run the application:

```bash
python password_generator.py
```

## Usage

When the program starts, enter the desired password length between 8 and 128 characters.

Example:

```text
PASSWORD GENERATOR
========================================

Enter password length (8-128 characters): 16
```

The program will generate a secure password and display its strength.

Example Output:

```text
Password Details:
Length: 16 characters
Strength: 95.27 bits
Status: SECURE

========================================
Your Password: aB7xK2mP9qR4tY8Z
========================================
```

## Project Structure

```text
python-password-generator/
│
├── password_generator.py
└── README.md
```

## How Password Strength Is Calculated

The application estimates password strength using entropy:

* Entropy is measured in bits.
* Higher entropy indicates a stronger password.
* Passwords with entropy greater than or equal to 50 bits are considered secure.

## Future Improvements

* Include special characters and symbols
* User-selectable character sets
* Password saving functionality
* Password history
* Graphical User Interface (GUI)
* Copy password directly to clipboard

## Author

**Shubh Tailor**
