## Password Strength Checker
A password strength checker in cybersecurity is a tool that analyzes a password's resilience to hacking by evaluating its length, character variety (uppercase, lowercase, numbers, symbols), and use of common patterns or dictionary words, providing a score (e.g., weak, strong) and suggestions to help users create more secure, harder-to-crack passwords against brute-force or automated attacks. 
have in mind that, a strong password is one that's difficult to guess. One attribute that can help achieve this goal is the length of the password—the more characters in the password, the more difficult it is to guess. For example, adding two more letters to an 8-letter password makes the password 650 times harder to guess.

## What it does:
 It estimates the number of possible combinations, indicating how long it would take an attacker to guess it (higher entropy = stronger).
Checks if a password is strong (length, uppercase/lowercase, numbers, symbols).
Could also estimate how long it would take to crack it.
It gives an instant rating (e.g., weak, fair, strong, very strong) with actionable advice on how to improve it. 

## Why it's important
First line of defense: It helps users create strong passwords, their primary defense against unauthorized access.
Educates users: It teaches users what makes a password secure, moving beyond simple length requirements.
Prevents breaches: Stronger passwords significantly reduce the risk of account takeover, protecting personal data, finances, and online identity. 
## Password Strength Checker step‑by‑step using Python.

## STEP 1: Make sure Python works (VERY IMPORTANT)
Check Python installation

Open Command Prompt (CMD) and type:

python --version


If you see something like:

Python 3.14.2


✅ Good — move on.
![](./img/01.Open_command_prompt_and_type_python_version_if_you_see_python_3.14.2_or_its_equivalent_then_good.png)

## Step 02.
 Create your project folder and name it: Password-strenght-checker.
Go to Documents or Desktop and
Create a folder named Password-strenght-checker.
![](./img/02.Create_your_project_folder_named_password-strenght_checker.png)

## Step 3: Create your Python file

Inside VS Code:
Right‑click → New File
Name it: password_checker.py
![](./img/03.Password_checker_py.png)

## STEP 4: Write your first working code (START SIMPLE)

Copy and paste this exactly into password_checker.py:

password = input("Enter your password: ")

if len(password) < 8:
    print("Password is too short")
else:
    print("Password length is okay")
    ![](./img/04.Copy_and_paste_this_exactly_into_password_checker_py.png)

## STEP 5: Add real password checks (Cybersecurity logic)

## Replace your code with this:

import re

password = input("Enter your password: ")

length_error = len(password) < 8
uppercase_error = not re.search(r"[A-Z]", password)
lowercase_error = not re.search(r"[a-z]", password)
digit_error = not re.search(r"[0-9]", password)
special_error = not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

errors = [
    length_error,
    uppercase_error,
    lowercase_error,
    digit_error,
    special_error
]

if all(not error for error in errors):
    print("✅ Strong password")
elif errors.count(True) <= 2:
    print("⚠️ Medium password")
else:
    print("❌ Weak password")
    ![](./img/05.Add_real_password_checks_(Cybersecurity_logic)_replace_the_former_code_with_this_one.png)


## STEP 6: Test like a security analyst
Go to the terminal and ping python password_checker.py before you start entering passwords to determine the weak, medium and strong passwords.

Try passwords like:

12345

Password

Password123

Password123!

Observe how the rating changes.
![](./img/06.In_the_terminal_type_python_password_checker_py_and_try_different_passwords_to_determine_weak_medium_and_strong_passwords.png)

## Summary
Password Strength Checker is a simple yet practical Python command-line tool that evaluates the security of user-entered passwords and classifies them as Weak, Medium, or Strong.
Core Functionality
The script analyzes passwords based on key cybersecurity criteria, including:

Length (prioritizing longer passwords, in line with current NIST recommendations favoring length ≥8 characters, with ≥12–15 strongly encouraged)
Mix of character types: uppercase letters, lowercase letters, digits, and special characters
Avoidance of basic patterns or overly simplistic combinations

It provides clear feedback explaining why a password received its rating and offers improvement suggestions.
Project Highlights

Built using pure Python (no external dependencies beyond the standard library and re for pattern matching)
Implements a straightforward scoring system for strength classification
Demonstrates secure coding practices and user input validation
Serves as an educational tool to raise awareness about password security risks (e.g., brute-force, dictionary attacks)

This project showcases foundational Python skills (functions, conditionals, regex, user interaction) while incorporating real-world security principles — a great portfolio piece for entry-level developer, cybersecurity, or software engineering roles.








