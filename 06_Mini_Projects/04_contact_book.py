# A simple contact book saved as JSON
import json
from pathlib import Path

DATA_FILE = Path("contacts.json")

def load_contacts():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return {}

def save_contacts(contacts):
    DATA_FILE.write_text(json.dumps(contacts, indent=4), encoding="utf-8")

contacts = load_contacts()
while True:
    print("\n1. Add/update  2. Search  3. List  4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        name = input("Name: ").strip()
        phone = input("Phone: ").strip()
        if name and phone:
            contacts[name] = phone
            save_contacts(contacts)
    elif choice == "2":
        name = input("Name to search: ").strip()
        print(contacts.get(name, "Contact not found"))
    elif choice == "3":
        for name, phone in contacts.items():
            print(name, phone)
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
