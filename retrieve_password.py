# Password Retriever

def load_data():
    try:
        with open("saved_passwords.txt", "r") as file:
            lines = file.readlines()
        return lines
    except FileNotFoundError:
        print("⚠️ No saved_passwords.txt file found!")
        return []

# Main
username = input("Enter your ID: ")
lines = load_data()
found = False

for line in lines:
    if line.startswith(f"ID: {username} "):
        found = True
        # Split line properly to extract details
        parts = line.strip().split(" | ")
        original = parts[1].replace("Original Password: ", "")
        cypher = parts[2].replace("Cypher Password: ", "")
        print(f"\n🔑 ID Found for {username}")
        print(f"➡️ Original Password: {original}")
        print(f"➡️ Cypher Password : {cypher}")
        break

if not found:
    print(f"\n❌ No password saved for this ID: {username}")
