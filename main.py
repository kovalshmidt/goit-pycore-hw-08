from storage import AddressBook
from repository import AddressBookRepository
from model import Record


def input_error(func):
    def inner(*args, **kwargs):
        function = func.__name__

        try:
            return func(*args, **kwargs)
        except IndexError:
            if function == "add_contact":
                return "Usage: add <name> <phone>"
            if function == "change_contact":
                return "Usage: change <name> <old_phone> <new_phone>"
            if function == "show_phone":
                return "Usage: phone <name>"
            if function == "add_birthday":
                return "Usage: add-birthday <name> <DD.MM.YYYY>"
            if function == "show-birthday":
                return "Usage: show-birthday <name>"
            return "Enter the argument for the command"
        except ValueError as e:
            return str(e)

    return inner


def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, book: AddressBook):
    name, phone_number = args[0], args[1]
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone_number:
        record.add_phone(phone_number)
    AddressBookRepository.save_data(book=book)

    return message


@input_error
def change_contact(args, book: AddressBook):
    name, old_phone, new_phone = args[0], args[1], args[2]
    record = book.find(name)
    if record:
        record.edit_phone(old_phone, new_phone)
        AddressBookRepository.save_data(book=book)
        return "Contact updated."
    else:
        return f"No contact found with name: {name}"


@input_error
def show_phone(args, book: AddressBook):
    name = args[0]
    record = book.find(name)
    if record:
        return f"{name}: {', '.join(str(p) for p in record.phones)}"
    else:
        return f"No contact found with name: {name}"


def show_all(book: AddressBook):
    if not book.data:
        return "No contacts found."
    result = []
    for record in book.data.values():
        birthday_str = f" ({record.birthday})" if record.birthday else ""
        phones_str = ", ".join(str(p) for p in record.phones)
        result.append(f"{record.name}{birthday_str}: {phones_str}")
    return "\n".join(result)


@input_error
def add_birthday(args, book: AddressBook):
    name, birthday_date = args[0], args[1]
    record = book.find(name)
    if record:
        record.add_birthday(birthday_date)
        AddressBookRepository.save_data(book=book)
        return "Birthday added."
    else:
        return f"No contact found with name: {name}"


@input_error
def show_birthday(args, book: AddressBook):
    name = args[0]
    record = book.find(name)
    if record:
        return f"{name}: {record.birthday}"
    else:
        return f"No contact found with name: {name}"


@input_error
def birthdays(book: AddressBook):
    birthdays_list = book.get_upcoming_birthdays()
    if birthdays_list:
        lines = [
            f"{b['name']}: {b['congratulation_date']}" for b in birthdays_list
        ]
        return "\n".join(lines)
    else:
        return "There are no upcoming birthdays"


def main():
    contacts = AddressBookRepository.load_data()
    if not contacts:
        contacts = AddressBook()

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue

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
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        elif command == "add-birthday":
            print(add_birthday(args, contacts))
        elif command == "show-birthday":
            print(show_birthday(args, contacts))
        elif command == "birthdays":
            print(birthdays(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
