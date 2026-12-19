class Order:
    def __init__(self, order_id, amount):
        self._order_id = order_id
        self._amount = amount

    def get_amount(self):
        return self._amount

    def get_order_id(self):
        return self._order_id

    def process(self):
        print(f"Processing generic order: {self._order_id}, amount: ${self._amount}")

    def print_receipt(self):
        print(f"Order {self._order_id} completed. Total: ${self._amount}")


class RestaurantOrder(Order):
    def __init__(self, order_id, amount, restaurant_name):
        super().__init__(order_id, amount)
        self.restaurant_name = restaurant_name

    def process(self):
        print(f"Processing restaurant order: {self.restaurant_name}, amount: ${self.get_amount()}")
        self.print_receipt()


class GroceryOrder(Order):
    def __init__(self, order_id, amount, store_name):
        super().__init__(order_id, amount)
        self.store_name = store_name

    def process(self):
        print(f"Processing grocery order at {self.store_name}, amount: ${self.get_amount()}")
        self.print_receipt()


class DiscountHelper:
    @staticmethod
    def apply_discount(amount, percent=None, fixed=None):
        if percent is not None:
            return amount * (1 - percent / 100)
        if fixed is not None:
            return amount - fixed
        return amount
