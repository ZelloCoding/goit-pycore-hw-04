def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def update_contact(args, contacts, action):
    name, phone = args
    contacts[name] = phone
    return f"Contact {action}."


def add_contact(args, contacts):
    return update_contact(args, contacts, "added")

def change_contact(args, contacts):
    return update_contact(args, contacts, "changed")

def get_contact_phone(args, contacts):
    return contacts[args[0]]

def get_all_contacts(contacts):
    if not contacts:  # словник порожній
        print("No contacts available.")
        return {}
    return contacts

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(get_contact_phone(args, contacts))
        elif command == "all":
            print(get_all_contacts(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
