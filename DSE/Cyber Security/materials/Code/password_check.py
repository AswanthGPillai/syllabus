def score_password(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(ch.isupper() for ch in password):
        score += 1
    if any(ch.islower() for ch in password):
        score += 1
    if any(ch.isdigit() for ch in password):
        score += 1
    if any(not ch.isalnum() for ch in password):
        score += 1

    return score


def describe_score(score):
    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Moderate"
    return "Strong"


sample_passwords = ["student123", "Data@2026", "Short1", "Secure#Pass2026"]

for password in sample_passwords:
    score = score_password(password)
    print(password, "=>", describe_score(score), f"({score}/5)")

