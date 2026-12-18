import string

def check_password(pwd):
    score = 0
    tips = []

    if len(pwd) >= 8:
        score += 1