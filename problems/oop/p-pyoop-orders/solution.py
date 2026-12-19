class Order:
    def __init__(self, order_id, amount):
        # TODO
        pass

    def get_amount(self):
        # TODO
        pass

    def get_order_id(self):
        # TODO
        pass

    def process(self):
        # TODO
        pass

    def print_receipt(self):
        # TODO
        pass


class RestaurantOrder(Order):
    def __init__(self, order_id, amount, restaurant_name):
        # TODO
        pass

    def process(self):
        # TODO
        pass


class GroceryOrder(Order):
    def __init__(self, order_id, amount, store_name):
        # TODO
        pass

    def process(self):
        # TODO
        pass


class DiscountHelper:
    @staticmethod
    def apply_discount(amount, percent=None, fixed=None):
        # TODO
        pass
