text = input("Enter text: ")
shift = 3

encrypted = ""

for char in text:
    if char.isalpha():
        encrypted += chr((ord(char.lower()) - 97 + shift) % 26 + 97)
    else:
        encrypted += char

print("Encrypted:", encrypted)