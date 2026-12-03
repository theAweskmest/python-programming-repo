import csv
import sys

FILENAME = "contacts.csv"

def create_file():
    with open(FILENAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Name', 'Phone', 'Email'])
    print("\nContact file created successfully!")

def add_contact():
    # Check if file exists
    try:
        with open(FILENAME, mode='r'):
            pass
    except FileNotFoundError:
        print("\nError: Please create the contact file first (Option 1).")
        return

    print()
    name = input("Enter the contact name: ")
    phone = input("Enter contact phone number: ")
    email = input("Enter contact email address: ")

    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([name, phone, email])
    print("Contact added successfully!")

def view_contacts():
    try:
        with open(FILENAME, mode='r') as file:
            reader = csv.reader(file)
            header = next(reader)

            print("\n--- All contacts ---")
            print(f"{header[0]:<20} {header[1]:<15} {header[2]:<25}")
            print("-" * 60)

            has_contacts = False
            for row in reader:
                if row:
                    has_contacts = True
                    print(f"{row[0]:<20} {row[1]:<15} {row[2]:<25}")

            if not has_contacts:
                print("No contacts found in the file.")
            print("-" * 60)
            return True

    except FileNotFoundError:
        print("\nError: No contact file found. Create one using Option 1.")
        return False

def modify_contact():
    # Output existing contacts
    if not view_contacts():
        return

    # Read content from the file into a list
    contacts = []
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        header = next(reader)
        for row in reader:
            if row:
                contacts.append(row)

    # Ask user to select editing entry
    search_name = input("\nEnter the exact name of the contact you want to edit: ")

    found_index = -1
    for i, contact in enumerate(contacts):
        if contact[0].lower() == search_name.lower():
            found_index = i
            break

    # If contact is not found, output error
    if found_index == -1:
        print("Error: Contact not found!")
        return

    # Ask user for new values
    print(f"\nEditing contact: {contacts[found_index][0]}")
    new_phone = input("Enter new phone number: ")
    new_email = input("Enter new email address: ")

    # Update array elements
    contacts[found_index][1] = new_phone
    contacts[found_index][2] = new_email

    print("The edit was successful!")

    # Update the file by writing all changes back
    with open(FILENAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(contacts)

def main():
    print("Welcome to the Contact Manager App")
    print("-" * 35)

    while True:
        print("\nPush the following options to perform the corresponding action:")
        print("1 - Create a new contact file")
        print("2 - Add new contact")
        print("3 - View all contacts")
        print("4 - Modify an existing contact")
        print("5 - Save and exit")

        selection = input("Enter your selection: ")
        print("-" * 35)

        if selection == '1':
            create_file()
        elif selection == '2':
            add_contact()
        elif selection == '3':
            view_contacts()
        elif selection == '4':
            modify_contact()
        elif selection == '5':
            print("\nSaving data and exiting. Goodbye!")
            sys.exit()
        else:
            print("\nInvalid option chosen. Please try again.")

if __name__ == '__main__':
    try:
        main()
    finally:
        print("\nCompleted by Lincoln Reeves")
