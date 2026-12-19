import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


@test("先建立再設定屬性")
def _():
    r = S.Rectangle()
    r.height = 15
    r.width = 20
    eq(300, r.calculate_area())
    eq(70, r.calculate_perimeter())


@test("建構元直接給寬高")
def _():
    r = S.Rectangle(3, 4)
    eq(12, r.calculate_area())
    eq(14, r.calculate_perimeter())
