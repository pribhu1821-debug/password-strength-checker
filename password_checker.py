import re
import getpass

# A few very common passwords that should always be rejected
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123",
    "password1", "iloveyou", "admin", "welcome", "letmein",
}


def evaluate_password(password: str) -> dict:
    """Check a password and return its score, rating and feedback."""
    score = 0
    feedback = []

    # 1. Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append("Use 12 or more characters for better security.")
    else:
        feedback.append("Password is too short. Use at least 8 characters.")

    # 2. Lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z).")

    # 3. Uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z).")

    # 4. Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers (0-9).")

    # 5. Special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Add special characters (e.g. ! @ # $ % &).")

    # 6. Common passwords and repeated characters
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("This is a very common password. Avoid it!")
    if re.search(r"(.)\1{2,}", password):
        score -= 1
        feedback.append("Avoid repeating the same character 3+ times (e.g. 'aaa').")

    score = max(score, 0)

    # Classification (max score = 6)
    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Medium"
    elif score == 5:
        rating = "Strong"
    else:
        rating = "Very Strong"

    if not feedback:
        feedback.append("Great job! Your password follows all best practices.")

    return {"score": score, "rating": rating, "feedback": feedback}


def main():
    print("=== Password Strength Checker ===")
    password = getpass.getpass("Enter a password (hidden while typing): ")

    result = evaluate_password(password)

    print(f"\nStrength : {result['rating']} ({result['score']}/6)")
    print("Feedback :")
    for tip in result["feedback"]:
        print(f"  - {tip}")


if __name__ == "__main__":
    main()
