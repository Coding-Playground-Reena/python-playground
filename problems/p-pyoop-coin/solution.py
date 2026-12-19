class Circle:
    PI = 3.14

    def __init__(self, radius=0.0):
        self.radius = radius

    def area(self):
        return Circle.PI * self.radius * self.radius

    def describe(self):
        return f"radius={self.radius} area={self.area()}"


class Coin(Circle):
    def __init__(self, radius=0.0, value=0):
        super().__init__(radius)
        self.value = value

    def describe(self):
        return f"value={self.value} " + super().describe()


def total_value(coins):
    return sum(c.value for c in coins)
