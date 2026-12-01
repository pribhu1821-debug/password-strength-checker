import string


def check_password(password):
    score = 0
    feedback = []

    # Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append("Use 12 or more characters.")
    else:
        feedback.append("Password is too short. Use at least 8 characters.")

    # Lowercase
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z).")

    # Uppercase
    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z).")

    # Numbers
    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers (0-9).")

    # Special characters
    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Add special characters (! @ # $ % &).")

    # Classification
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return score, strength, feedback


password = input("Enter your password: ")
score, strength, feedback = check_password(password)

print("\nStrength:", strength, f"({score}/6)")

if feedback:
    print("How to improve:")
    for tip in feedback:
        print("-", tip)
else:
    print("Great! Your password is secure.")
