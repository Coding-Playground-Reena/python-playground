import solution as S
from check import test, eq, near, yes, no, lines, out  # noqa: F401


def fresh():
    S.Book.reset()
    S.Member.reset()


@test("自動編號從 101 開始，info 格式")
def _():
    fresh()
    a = S.Book("Design Patterns", "GoF")
    b = S.Book("Refactoring")
    eq("Book[id=101, title=Design Patterns, author=GoF]", a.info())
    eq("Book[id=102, title=Refactoring, author=Unknown]", b.info())


@test("指定 id；重複的 id 改用自動遞增")
def _():
    fresh()
    a = S.Book("Clean Code", "Robert C. Martin", 500)
    b = S.Book("Other", "X", 500)
    eq(500, a.id)
    yes(b.id != 500, "重複的 id 應該改用自動遞增")


@test("借書與統計")
def _():
    fresh()
    lib = S.Library("City Library")
    lib.addBook(S.Book("Design Patterns", "GoF"))
    lib.addBook(S.Book("Clean Code", "Robert C. Martin", 700))
    alice = S.Member("Alice")
    lib.register(alice)
    yes(alice.borrow_bookID(700, lib), "id=700 應該借得到")
    alice.borrow_book(lib.find_book("Design Patterns"))
    eq("Member[name=Alice, borrowed=2]", alice.profile())
    eq("Library Stats - books: 2, members: 1", lib.stats())


@test("找不到書：回傳 False 並印出訊息")
def _():
    fresh()
    lib = S.Library("L")
    bob = S.Member("Bob")
    res = []
    text = out(lambda: res.append(bob.borrow_bookID(999, lib)))
    lines("Book with id=999 not found.", text)
    no(res[0], "找不到時應回傳 False")
    eq("Member[name=Bob, borrowed=0]", bob.profile())
