compatible = {
    'O-': ['O-', 'A-', 'B-', 'AB-'],
    'O+': ['O+', 'A+', 'B+', 'AB+'],
    'A-': ['A-', 'AB-'],
    'A+': ['A+', 'AB+'],
    'B-': ['B-', 'AB-'],
    'B+': ['B+', 'AB+'],
    'AB-': ['AB-'],
    'AB+': ['AB+']
}

donors = []     # {"name": str, "blood_type": str, "phone": str}
recipients = [] # {"name": str, "blood_type": str, "phone": str}

def add_donor():
    print("\n--- Add Donor ---")
    name = input("Name: ")
    btype = input("Blood type (O+, A-, etc.): ").upper()
    phone = input("Phone: ")
    donors.append({"name": name, "blood_type": btype, "phone": phone})
    print("Donor added.")

def add_recipient():
    print("\n--- Add Recipient ---")
    name = input("Name: ")
    btype = input("Blood type (O+, A-, etc.): ").upper()
    phone = input("Phone: ")
    recipients.append({"name": name, "blood_type": btype, "phone": phone})
    print("Recipient added.")

def match():
    print("\n--- Matching Donors to Recipients ---")
    matches = []
    for donor in donors[:]:
        for recipient in recipients[:]:
            if recipient["blood_type"] in compatible[donor["blood_type"]]:
                matches.append((donor, recipient))
                donors.remove(donor)
                recipients.remove(recipient)
                break
    if matches:
        for d, r in matches:
            print(f"{d['name']} ({d['blood_type']}, {d['phone']}) → {r['name']} ({r['blood_type']}, {r['phone']})")
    else:
        print("No matches found.")

def list_data(title, data):
    print(f"\n--- {title} ---")
    for item in data:
        print(f"{item['name']} | {item['blood_type']} | {item['phone']}")

def menu():
    while True:
        print("\n=== Blood Bank Matching System ===")
        print("1. Add Donor")
        print("2. Add Recipient")
        print("3. Run Matching")
        print("4. View Donors")
        print("5. View Recipients")
        print("6. Exit")
        choice = input("Choose option: ")
        if choice == '1':
            add_donor()
        elif choice == '2':
            add_recipient()
        elif choice == '3':
            match()
        elif choice == '4':
            list_data("Donors", donors)
        elif choice == '5':
            list_data("Recipients", recipients)
        elif choice == '6':
            break
        else:
            print("Not a valid option. Try again.")

if __name__ == "__main__":
    menu()