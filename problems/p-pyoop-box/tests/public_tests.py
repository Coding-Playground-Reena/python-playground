import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


@test("改盒子並回傳舊值")
def _():
    b = S.Box(100)
    eq(100, S.change_box(b, 999))
    eq(999, b.get_value())


@test("全部重設")
def _():
    boxes = [S.Box(1), S.Box(2), S.Box(3)]
    S.reset_all(boxes, 0)
    eq([0, 0, 0], [b.get_value() for b in boxes])


@test("交換裡面的值")
def _():
    a, b = S.Box("x"), S.Box("y")
    S.swap_values(a, b)
    eq("y", a.get_value())
    eq("x", b.get_value())
