# Contact Book Program
# Manages a simple contact book with add, view, and search functionalities

contacts = []  # List to store contacts as dictionaries

def add_contact():
    """Function to add a new contact"""
    name = input("Enter contact name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    phone = input("Enter phone number (10 digits): ").strip()
    if not phone.isdigit() or len(phone) != 10:
        print("Invalid phone number. It must be exactly 10 digits and numeric.")
        return
    contacts.append({"name": name, "phone": phone})
    print(f"Contact '{name}' added successfully.")

def view_contacts():
    """Function to display all contacts"""
    if not contacts:
        print("No contacts found.")
    else:
        print("All Contacts:")
        for contact in contacts:
            print(f"Name: {contact['name']}, Phone: {contact['phone']}")

def search_contact():
    """Function to search for a contact by name (case-insensitive)"""
    name = input("Enter name to search: ").strip().lower()
    if not name:
        print("Name cannot be empty.")
        return
    found_contacts = [c for c in contacts if c['name'].lower() == name]
    if found_contacts:
        contact = found_contacts[0]
        print(f"Found: Name: {contact['name']}, Phone: {contact['phone']}")
    else:
        print("Contact not found.")

def main():
    """Main function for menu-driven interface"""
    while True:
        print("\nContact Book Menu:")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")

if __name__ == "__main__":
    main()
