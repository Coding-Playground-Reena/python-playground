import math
from abc import ABC, abstractmethod


class Shape(ABC):
    def __init__(self, name):
        # TODO
        pass

    @abstractmethod
    def area(self):
        pass

    def describe(self):
        # TODO
        pass


class Circle(Shape):
    def __init__(self, radius):
        # TODO
        pass

    def area(self):
        # TODO
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        # TODO
        pass

    def area(self):
        # TODO
        pass


class Triangle(Shape):
    def __init__(self, base, height):
        # TODO
        pass

    def area(self):
        # TODO
        pass


def total_area(shapes):
    # TODO
    pass


def largest(shapes):
    # TODO
    pass
