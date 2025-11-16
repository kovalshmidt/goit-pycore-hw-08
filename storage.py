from collections import UserDict
from datetime import datetime, timedelta
from model import Record


class AddressBook(UserDict):

    def add_record(self, record):
        key = record.name.value
        if key not in self.data:
            self.data[key] = record

    def find(self, name) -> 'Record':
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            self.data.pop(name)

    def get_upcoming_birthdays(self) -> list:
        upcoming_birthdays = []
        today = datetime.today().date()
        end_date = today + timedelta(days=7)

        for record in self.data.values():
            # Get user birthdat or skip if error
            try:
                birthday_date = datetime.strptime(
                    str(record.birthday),
                    "%d.%m.%Y"
                ).date()
            except ValueError:
                print(
                    f"Error in date format for {record.name}: "
                    f"{record.birthday}"
                )
                continue

            # Transform in this year date
            birthday_this_year = birthday_date.replace(year=today.year)

            # Set next year for a passed birthday
            if birthday_this_year < today:
                birthday_this_year = birthday_date.replace(year=today.year + 1)

            # Check if the birthday is in the upcoming 7 days
            if today <= birthday_this_year < end_date:
                congratulation_date = birthday_this_year
                day_of_week = birthday_this_year.weekday()

                if day_of_week == 5:
                    congratulation_date = (
                        birthday_this_year
                        + timedelta(days=2)
                    )
                elif day_of_week == 6:
                    congratulation_date = (
                        birthday_this_year
                        + timedelta(days=1)
                    )

                upcoming_birthdays.append({
                    "name": record.name, "congratulation_date":
                    congratulation_date.strftime("%d.%m.%Y")
                })

        return upcoming_birthdays
