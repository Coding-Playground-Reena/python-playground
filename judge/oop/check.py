"""測試用的小工具（評分與本機執行共用）。測試檔（public_tests.py／hidden_tests.py）只用這裡的東西：

    import solution as S
    from check import test, eq, near, yes, no, lines, out

    @test("名稱")
    def _():
        eq("預期", S.Book("a", "b").info())
"""
import contextlib
import io

REGISTRY: list = []      # (名稱, 函式)；runner 依載入順序執行


class Fail(AssertionError):
    """一個沒通過的檢查：expected／actual 只在『隱藏測試』且學生選擇查看時才會顯示給學生。"""
    def __init__(self, message, expected="", actual=""):
        super().__init__(message)
        self.expected, self.actual = str(expected), str(actual)


def test(name):
    def deco(fn):
        REGISTRY.append((name, fn))
        return fn
    return deco


def eq(expected, actual, msg="結果不對"):
    if str(expected) != str(actual):
        raise Fail(msg, expected, actual)


def near(expected, actual, tol=1e-6):
    if abs(expected - actual) > tol:
        raise Fail("數值不對", expected, actual)


def yes(cond, msg):
    if not cond:
        raise Fail(msg, "True", "False")


def no(cond, msg):
    if cond:
        raise Fail(msg, "False", "True")


def _norm(s):
    return "\n".join(l.rstrip() for l in s.replace("\r\n", "\n").split("\n")).rstrip()


def lines(expected, actual):
    """輸出要一致：比對時忽略每行行尾空白與結尾空行。"""
    if _norm(expected) != _norm(actual):
        raise Fail("輸出不對", _norm(expected), _norm(actual))


def out(fn):
    """執行 fn，回傳這段期間印到 stdout 的內容。"""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn()
    return buf.getvalue()
