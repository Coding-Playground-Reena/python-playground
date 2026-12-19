import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


@test("設定半徑與面積")
def _():
    c = S.Circle()
    c.set_radius(4.0)
    near(50.24, c.area())
    eq(4.0, c.get_radius())


@test("show_area 輸出")
def _():
    c = S.Circle(4.0)
    lines("radius = 4.0\narea = 50.24", out(c.show_area))


@test("負數半徑被忽略")
def _():
    c = S.Circle()
    c.set_radius(4.0)
    c.set_radius(-1)
    eq(4.0, c.get_radius())
