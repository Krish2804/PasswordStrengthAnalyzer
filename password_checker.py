import re

def score_password(password):
    suggestions = []
    score = 0

    if len(password) < 6:
        suggestions.append("Too short (minimum 6 characters)")
    elif len(password) < 10:
        suggestions.append("Try to use 10+ characters")
        score += 1
    else:
        score += 2

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Include numbers")

    if re.search(r"[!@#$%^&*()_+=\-{}[\]:;\"'<>?,./]", password):
        score += 1
    else:
        suggestions.append("Add special characters")

    if re.search(r"(.)\1\1", password):
        suggestions.append("Avoid repeating characters (e.g., aaa)")

    if re.match(r"^[a-zA-Z0-9]+$", password):
        suggestions.append("Use a mix of characters and symbols")

    if password.lower() in common_passwords:
        suggestions.append("Avoid common passwords")

    return score, suggestions

# Add a sample dictionary of common passwords
common_passwords = [
    "password", "123456", "123456789", "admin", "qwerty", "iloveyou", "123123"
]

