# 圖書館系統

設計三個類別：`Book`、`Member`、`Library`。

## Book

- `Book(title, author="Unknown", id=None)`
  - 沒給 `id`：自動遞增，**第一本是 101**
  - 有給 `id`：使用那個 id；**如果這個 id 已經被別的書用過**，改用自動遞增的 id
- 類別變數：下一個自動編號、已使用的 id、館藏總數 `catalogSize`（每建立一本書加 1）
- `Book.getCatalogSize()`：回傳目前館藏總數（類別方法，用 `@classmethod`）
- `info()`：`Book[id=101, title=Clean Code, author=Robert C. Martin]`
- `Book.reset()`：類別方法，把編號回到 101、清空已使用 id、館藏歸零（**評分時每個測試開始前會呼叫它**）

## Member

- `Member(name)`：每建立一位會員，類別變數 `memberCount` 加 1
- `borrow_book(book)`：借書，`borrowedCount` 加 1
- `borrow_bookID(bookId, library)`：用編號借書：到 `library` 裡找（`library.find_id(bookId)`），找得到就借並回傳 `True`；找不到就印 `Book with id=<id> not found.` 並回傳 `False`（**不可丟出例外**）
- `Member.getMemberCount()`：類別方法，回傳會員總數
- `profile()`：`Member[name=Alice, borrowed=2]`
- `Member.reset()`：類別方法，`memberCount` 歸零

## Library

- `Library(name)`；有 `books`、`members` 兩個串列
- `addBook(book)`、`register(member)`
- `find_book(title)`、`find_id(id)`：找不到回傳 `None`
- `stats()`：`Library Stats - books: X, members: Y`。X 與 Y 要用 `Book.getCatalogSize()`、`Member.getMemberCount()` 取得，**不可以**去數 `Library` 裡的串列。

> 只要編輯 `solution.py`。起始檔已經放好空殼讓它能執行，你要把 `TODO` 補完；不要改類別與方法的名稱。
