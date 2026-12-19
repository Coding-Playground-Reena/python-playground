class Book:
    # TODO: 類別變數（下一個編號、已使用的 id、館藏總數）

    def __init__(self, title, author="Unknown", id=None):
        # TODO
        pass

    @classmethod
    def getCatalogSize(cls):
        # TODO
        pass

    def info(self):
        # TODO
        pass

    @classmethod
    def reset(cls):
        # TODO
        pass


class Member:
    # TODO: 類別變數 memberCount

    def __init__(self, name):
        # TODO
        pass

    def borrow_book(self, book):
        # TODO
        pass

    def borrow_bookID(self, bookId, library):
        # TODO
        pass

    @classmethod
    def getMemberCount(cls):
        # TODO
        pass

    def profile(self):
        # TODO
        pass

    @classmethod
    def reset(cls):
        # TODO
        pass


class Library:
    def __init__(self, name):
        # TODO
        pass

    def addBook(self, book):
        # TODO
        pass

    def register(self, member):
        # TODO
        pass

    def find_book(self, title):
        # TODO
        pass

    def find_id(self, id):
        # TODO
        pass

    def stats(self):
        # TODO
        pass
