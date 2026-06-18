# Password Strength Checker

## Overview

This project is a Password Strength Checker developed in Python.

The application validates a password according to common security requirements and displays appropriate warnings when a requirement is not satisfied.

## Features

* Checks minimum password length
* Checks for uppercase letters
* Checks for lowercase letters
* Checks for digits
* Checks for special characters
* Displays security warnings
* Identifies strong passwords

## Technologies Used

* Python 3

## How to Run

Open a terminal in the project folder and run:

```bash
python password_strength_checker.py
```

Enter a password when prompted.

## Example

Weak password:

```text
abc
```

Output:

```text
Warning: Password must be at least 8 characters long.
Warning: Password must contain an uppercase letter.
Warning: Password must contain a digit.
Warning: Password must contain a special character.
```

Strong password:

```text
Password123!
```

Output:

```text
Password is strong.
```

## Security Concepts

This project demonstrates:

* Password Validation
* Password Complexity
* User Input Validation
* Basic Authentication Security Principles

## Author

Angjela Zefi
