# Contact Book Application
# Requirements:
# - Add, Search, Update, Delete contacts
# - Store contacts in dictionary (name as key)
# - Menu using if/elif/else
# - Loop keeps program running
# - Handle invalid input with exceptions

def display_menu():
    print("Contact Book:")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Show All Contacts")
    print("6. Exit")

def add_contact(contacts):
    try:
        name = input("Enter name: ").strip()
        if name in contacts:
            print("Contact already exists!")
            return
        phone = input("Enter phone: ").strip()
        email = input("Enter email: ").strip()
        contacts[name] = {"phone": phone, "email": email}
        print("Contact added successfully!")
    except Exception as e:
        print(f"Error: {e}")

def search_contact(contacts):
    try:
        name = input("Enter name to search: ").strip()
        if name in contacts:
            print(f"Name: {name}, Phone: {contacts[name]['phone']}, Email: {contacts[name]['email']}")
        else:
            print("Contact not found.")
    except Exception as e:
        print(f"Error: {e}")

def update_contact(contacts):
    try:
        name = input("Enter name to update: ").strip()
        if name in contacts:
            phone = input("Enter new phone (leave blank to keep old): ").strip()
            email = input("Enter new email (leave blank to keep old): ").strip()

            if phone:
                contacts[name]['phone'] = phone
            if email:
                contacts[name]['email'] = email
            print("Contact updated successfully!")
        else:
            print("Contact not found.")
    except Exception as e:
        print(f"Error: {e}")

def delete_contact(contacts):
    try:
        name = input("Enter name to delete: ").strip()
        if name in contacts:
            del contacts[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found.")
    except Exception as e:
        print(f"Error: {e}")

def show_all_contacts(contacts):
    if not contacts:
        print("No contacts found.")
    else:
        print("\n--- All Contacts ---")
        for name, info in contacts.items():
            print(f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}")

def main():
    contacts = {}
    while True:
        display_menu()
        try:
            choice = int(input("Choose an option: "))
            if choice == 1:
                add_contact(contacts)
            elif choice == 2:
                search_contact(contacts)
            elif choice == 3:
                update_contact(contacts)
            elif choice == 4:
                delete_contact(contacts)
            elif choice == 5:
                show_all_contacts(contacts)
            elif choice == 6:
                print("Exiting Contact Book!")
                break
            else:
                print("Invalid option, please choose again.")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()