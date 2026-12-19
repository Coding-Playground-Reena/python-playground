import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


@test("單筆小計")
def _():
    near(900.0, S.BookItem("Python Programming", 450, 2).get_total_price())


@test("單筆輸出格式")
def _():
    text = out(lambda: S.BookItem("Python Programming", 450, 2).show_book_info())
    lines("Name: Python Programming\nUnit Price: $450.0\nQuantity: 2\nSubtotal: $900.0\n---------------------", text)


@test("整張訂單總額")
def _():
    o = S.Order()
    o.add_item(S.BookItem("Python Programming", 450, 2))
    o.add_item(S.BookItem("Data Structure", 600, 1))
    o.add_item(S.BookItem("Algorithm", 500, 3))
    near(3000.0, o.get_total())
