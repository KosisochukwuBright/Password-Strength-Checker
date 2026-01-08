STEP 5: Add real password checks (Cybersecurity logic)

Replace your code with this:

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
