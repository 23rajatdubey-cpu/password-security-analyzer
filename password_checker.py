
# Password Security Analyzer

def check_password(password):
    score = 0

    if len(password) >= 12:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(not c.isalnum() and not c.isspace()
           for c in password):
        score += 1

    if score == 5:
        return "Strong"
    elif score >= 3:
        return "Moderate"
    else:
        return "Weak"


print("Welcome to Password Security Analyzer")

password = input("Enter a sample password: ")
result = check_password(password)

print("Password Strength:", result)
