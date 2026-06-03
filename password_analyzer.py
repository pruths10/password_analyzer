import re
import math
import random
import string

common_passwords = [
    "password", "123456", "12345678", "qwerty",
    "admin", "welcome", "abc123", "letmein"
]

def calculate_entropy(password):
    charset = 0

    if re.search(r'[a-z]', password):
        charset += 26
    if re.search(r'[A-Z]', password):
        charset += 26
    if re.search(r'[0-9]', password):
        charset += 10
    if re.search(r'[^A-Za-z0-9]', password):
        charset += 32

    if charset == 0:
        return 0

    return round(len(password) * math.log2(charset), 2)

def estimate_crack_time(entropy):
    guesses_per_second = 1_000_000_000

    combinations = 2 ** entropy
    seconds = combinations / guesses_per_second

    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        return f"{seconds/60:.2f} minutes"
    elif seconds < 86400:
        return f"{seconds/3600:.2f} hours"
    elif seconds < 31536000:
        return f"{seconds/86400:.2f} days"
    else:
        return f"{seconds/31536000:.2f} years"

def analyze_password(password):

    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 12 characters")

    if re.search(r'[A-Z]', password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    if re.search(r'[a-z]', password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    if re.search(r'[0-9]', password):
        score += 1
    else:
        suggestions.append("Add numbers")

    if re.search(r'[^A-Za-z0-9]', password):
        score += 2
    else:
        suggestions.append("Add special characters")

    if password.lower() in common_passwords:
        score = 0
        suggestions.append("Password found in common password database")

    entropy = calculate_entropy(password)

    if score <= 2:
        strength = "WEAK"
    elif score <= 5:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    print("\n========== SECURITY REPORT ==========")
    print("Password Strength :", strength)
    print("Security Score    :", score, "/ 8")
    print("Password Length   :", len(password))
    print("Entropy           :", entropy, "bits")
    print("Estimated Crack Time :", estimate_crack_time(entropy))

    if suggestions:
        print("\nRecommendations:")
        for s in suggestions:
            print("•", s)

def generate_password(length=16):

    chars = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        "!@#$%^&*()_+-="
    )

    password = ''.join(random.choice(chars) for _ in range(length))
    return password

while True:

    print("\n===== PASSWORD SECURITY ANALYZER =====")
    print("1. Analyze Password")
    print("2. Generate Strong Password")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        pwd = input("Enter Password: ")
        analyze_password(pwd)

    elif choice == "2":
        print("\nGenerated Password:")
        print(generate_password())

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid Choice")