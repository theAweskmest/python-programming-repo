# Function to obtain a string
def get_string_input(prompt):
    user_input = input(prompt)
    return user_input

# Function to find substring
def find_substring(main_str, sub_str):
    print("\nSearching for substring within the main string content, please wait!")
    print("---------------------------------------------------------------------")

    # Check if the substring exists in the main string
    if sub_str in main_str:
        # Locate the starting index
        index = main_str.find(sub_str)
        print(f"'{sub_str}' was found in the main string at index {index}.")
        return index
    else:
        print(f"'{sub_str}' was not found in the main string.")
        return -1

# Function to ask the user to replace substring
def replace_substring(main_str, sub_str):
    print("\nInitiating the string replacement process!")
    print("------------------------------------------")

    # Loop continuously
    while True:
        choice = input(f"Do you want to replace '{sub_str}' with something else (y/n)? ").lower()

        if choice == 'y':
            replacement = input("Enter the replacement string: ")
            # Use the .replace() string method
            updated_str = main_str.replace(sub_str, replacement)
            print(f"New String: {updated_str}")
            return updated_str
        elif choice == 'n':
            print("No replacement was made.")
            return main_str
        else:
            print("Invalid entry. Please enter 'y' for yes or 'n' for no.")

# Main function
def main():
    print("Welcome to the String Replacement Tool!")
    print("---------------------------------------")

    main_string = get_string_input("Enter the string to search through: ")
    sub_string = get_string_input("Enter the string to search for: ")

    # If index is acceptable, offer replacement
    found_index = find_substring(main_string, sub_string)

    if found_index != -1:
        main_string = replace_substring(main_string, sub_string)

    print("\nThank you for using our program!")
    print("Completed by Lincoln Reeves")

if __name__ == "__main__":
    main()
