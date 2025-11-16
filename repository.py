import pickle
from storage import AddressBook


class AddressBookRepository:
    FILE_NAME = "addressbook.pkl"

    @classmethod
    def save_data(cls, book: AddressBook):
        with open(cls.FILE_NAME, "wb") as f:
            pickle.dump(book, f)

    @classmethod
    def load_data(cls):
        try:
            with open(cls.FILE_NAME, "rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            return AddressBook()
