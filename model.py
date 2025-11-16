from datetime import datetime


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    def __init__(self, name):
        super().__init__(name)


class Phone(Field):
    def __init__(self, phone_number):
        if len(phone_number) == 10 and phone_number.isdigit():
            super().__init__(phone_number)
        else:
            raise ValueError(
                f"Wrong phone number '{phone_number}' format. "
                "Expected xxxxxxxxxx"
            )

    def __str__(self):
        return super().__str__()


class Birthday(Field):
    def __init__(self, birthday_date):
        try:
            datetime.strptime(birthday_date, "%d.%m.%Y")
            super().__init__(birthday_date)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone_number):
        self.phones.append(Phone(phone_number))

    def add_birthday(self, birthday_date):
        birthday = Birthday(birthday_date)
        self.birthday = birthday

    def remove_phone(self, phone_number):
        phone = self.find_phone(phone_number)
        if phone:
            self.phones.remove(phone)

    def edit_phone(self, old_phone, new_phone):
        phone = self.find_phone(old_phone)
        if phone:
            index = self.phones.index(phone)
            self.phones[index] = Phone(new_phone)

    def find_phone(self, phone_number) -> Phone:
        for phone in self.phones:
            if phone_number == phone.value:
                return phone
        return None

    def delete_phone(self, phone_number):
        phone = self.find_phone(phone_number)
        if phone:
            self.phones.remove(phone)

    def __str__(self):
        phones_str = "; ".join(p.value for p in self.phones)
        return (
            f"Contact name: {self.name.value}, "
            f"phones: {phones_str}"
        )
