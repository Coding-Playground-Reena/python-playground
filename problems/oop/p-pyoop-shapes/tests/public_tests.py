import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


import math


@test("各圖形面積")
def _():
    near(math.pi * 4, S.Circle(2).area())
    near(12.0, S.Rectangle(3, 4).area())
    near(6.0, S.Triangle(3, 4).area())


@test("describe 用到子類別的面積")
def _():
    eq("Circle area=12.57", S.Circle(2).describe())
    eq("Rectangle area=12.00", S.Rectangle(3, 4).describe())


@test("總面積")
def _():
    near(18.0, S.total_area([S.Rectangle(3, 4), S.Triangle(3, 4)]))
