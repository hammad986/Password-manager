# Custom mapping dictionary
mapping = {
    "A": "[", "B": "!", "C": "@", "D": "#", "E": "$", "F": "%",
    "G": "^", "H": "&", "I": "*", "J": "(", "K": ")", "L": "-",
    "M": "_", "N": "=", "O": "+", "P": "{", "Q": "}", "R": ";",
    "S": ":", "T": "'", "U": "0", "V": ",", "W": ".", "X": "/",
    "Y": "?", "Z": "\"",
    "a": "[", "b": "!", "c": "@", "d": "#", "e": "$", "f": "%",
    "g": "^", "h": "&", "i": "*", "j": "(", "k": ")", "l": "-",
    "m": "_", "n": "=", "o": "+", "p": "{", "q": "}", "r": ";",
    "s": ":", "t": "'", "u": "0", "v": ",", "w": ".", "x": "/",
    "y": "?", "z": "\"",
    "1": "|", "2": "~", "3": "]", "4": "<", "5": ">", "6": "?",
    "7": "~", "8": "v", "9": "H", "0": "m"
}

# Encode function
def encode_password(password):
    encoded = ""
    for char in password:
        if char in mapping:
            encoded += mapping[char]
        else:
            encoded += char
    return encoded

# Load file data
def load_data():
    try:
        with open("saved_passwords.txt", "r") as file:
            lines = file.readlines()
        return lines
    except FileNotFoundError:
        return []

# Save file data
def save_data(lines):
    with open("saved_passwords.txt", "w") as file:
        file.writelines(lines)

# Main
username = input("Enter your ID: ")
password = input("Enter your Password: ")

cypher_password = encode_password(password)
lines = load_data()
print(f"your cypher password is: {cypher_password}")
found = False

for i, line in enumerate(lines):
    if line.startswith(f"ID: {username} "):
        found = True
        print(f"You already having a password of {username} as : {password} ")
        choice = input(f"\n⚠️ Do you want to edit your password of {username}? (yes/no): ").lower()
        if choice == "yes":
            lines[i] = f"ID: {username} | Original Password: {password} | Cypher Password: {cypher_password}\n"
            save_data(lines)
            print("\n✅ Password updated successfully!")
        else:
            print("\n❌ Password not changed.")
        break

if not found:
    lines.append(f"ID: {username} | Original Password: {password} | Cypher Password: {cypher_password}\n")
    save_data(lines)
    print("\n✅ New ID added successfully!")
