password = input("Enter password: ")

score = 0

if len(password) >= 8:
    score += 1
if any(c.isupper() for c in password):
    score += 1
if any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1

if score >= 4:
    print("Strong Password")
elif score >= 2:
    print("Medium Password")
else:
    print("Weak Password")
