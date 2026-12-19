import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


@test("父類別 process")
def _():
    lines("Processing generic order: G1, amount: $50.0", out(S.Order("G1", 50.0).process))


@test("餐廳訂單")
def _():
    lines("Processing restaurant order: Pasta House, amount: $1200.0\nOrder R1 completed. Total: $1200.0",
          out(S.RestaurantOrder("R1", 1200.0, "Pasta House").process))


@test("超商訂單")
def _():
    lines("Processing grocery order at Mart, amount: $800.0\nOrder G2 completed. Total: $800.0",
          out(S.GroceryOrder("G2", 800.0, "Mart").process))


@test("兩種折扣")
def _():
    near(1080.0, S.DiscountHelper.apply_discount(1200.0, percent=10))
    near(1190.0, S.DiscountHelper.apply_discount(1200.0, fixed=10))
