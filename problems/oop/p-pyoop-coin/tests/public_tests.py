import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


@test("圓形描述")
def _():
    eq("radius=2.0 area=12.56", S.Circle(2.0).describe())


@test("硬幣描述包含父類別的描述")
def _():
    eq("value=5 radius=1.0 area=3.14", S.Coin(1.0, 5).describe())


@test("硬幣是一種圓形")
def _():
    yes(isinstance(S.Coin(1.0, 5), S.Circle), "Coin 要繼承 Circle")
    near(3.14, S.Coin(1.0, 5).area())


@test("面額總和")
def _():
    eq(16, S.total_value([S.Coin(1.0, 5), S.Coin(2.0, 10), S.Coin(0.5, 1)]))
