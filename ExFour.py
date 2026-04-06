class Book:
    def __init__(self, name, price):
        self._name = name
        self._price = price

    def get_name(self):
        return self._name

    def get_price(self):
        return self._price

    def set_name(self, name):
        if not name:
            print("Sai rồi")
        else:
            self._name = name

    def set_price(self, price):
        if not price or price <= 0:
            print("Sai rồi")
        else:
            self._price = price

book = Book("Dưa hấu", 60)
print(f"Tên: {book.get_name()}, Giá: {book.get_price()}")