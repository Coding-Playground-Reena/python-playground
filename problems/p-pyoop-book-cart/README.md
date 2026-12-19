# 線上書店購物車

使用者可以購買多本書。請設計兩個類別：`BookItem`（一筆購買的書）與 `Order`（整張訂單）。

## BookItem

- `BookItem(title, price, quantity)`
- `get_total_price()`：單價 × 數量
- `show_book_info()`：印出（每行用 `print`）

```
Name: Python Programming
Unit Price: $450.0
Quantity: 2
Subtotal: $900.0
---------------------
```

最後一行是 21 個減號 `-`。數字都用 `float` 顯示（`450` 要印成 `450.0`）。

## Order

- `Order()`：一開始沒有任何書
- `add_item(item)`：加入一筆
- `get_total()`：整張訂單的總金額
- `show_all()`：依加入順序呼叫每筆的 `show_book_info()`，最後印 `Total Order Amount: $<總金額>`

## 範例

加入 450×2、600×1、500×3 三筆之後，`get_total()` 是 `3000.0`，`show_all()` 最後一行是 `Total Order Amount: $3000.0`。

> 只要編輯 `solution.py`。起始檔已經放好空殼讓它能執行，你要把 `TODO` 補完；不要改類別與方法的名稱。
