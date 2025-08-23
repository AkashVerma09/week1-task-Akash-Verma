# week1-task-Akash-Verma
📒 Contact Book Application
A simple Python command-line application to manage contacts. It allows users to add, search, update, delete, and display contacts stored in memory using a dictionary-based data structure.

Features - 
Add Contact: Store a new contact with name, phone, and email.

Search Contact: Find a contact by name.

Update Contact: Modify phone and/or email of an existing contact.

Delete Contact: Remove a contact by name.

Show All Contacts: Display all contacts with their details.

Exit Program: Close the application safely.

🛠 Key Concepts Demonstrated

1. Dictionary as Data Store
Contacts are stored in a Python dictionary with the name as the key.
Each contact contains another dictionary holding "phone" and "email".

python
contacts = {
    "Alice": {"phone": "1234567890", "email": "alice@example.com"},
    "Bob": {"phone": "9876543210", "email": "bob@example.com"}
}

2. Menu-Driven Program
A menu loop (while True) keeps the program running until the user chooses Exit.

Options are handled with if / elif / else to call the correct function.

📌 3. Functions for Modularity
Each action is handled by a separate function:

add_contact() → Adds a new entry.

search_contact() → Looks up by name.

update_contact() → Updates details.

delete_contact() → Removes a record.

show_all_contacts() → Displays all saved contacts.

This improves readability and reusability.

📌 4. Input Handling and Validation
User input is taken using input().

Extra spaces are removed with .strip().

Invalid entries are handled using try/except, ensuring the application won’t crash on wrong input.

Example: Handling non-numeric menu input with a ValueError exception.

📌 5. Defensive Programming
Prevents duplicate entries when adding contacts.

Prevents updates or deletions of non-existent contacts.

Ensures blank inputs don’t overwrite existing values during updates.

▶️ How to Run
Save the code to a file, e.g., contact_book.py.

Run the application with:

bash
python contact_book.py
Follow the on-screen instructions to interact with the Contact Book.

📖 Example Usage
text
==== Contact Book ====
1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. Show All Contacts
6. Exit
Choose an option: 1
Enter name: Alice
Enter phone: 12345
Enter email: alice@example.com
✅ Contact added successfully!
💡 Learning Outcomes
By building this project, you will practice:

Core Python concepts (loops, conditionals, functions).

Data structures (dictionary operations).

Exception handling for safer programs.

Menu-driven CLI applications for better user interaction
