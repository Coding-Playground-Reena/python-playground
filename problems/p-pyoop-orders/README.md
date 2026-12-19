# 線上外送訂餐

## Order（父類別）

- `Order(order_id, amount)`
- `get_amount()`、`get_order_id()`
- `process()`：印出 `Processing generic order: <order_id>, amount: $<amount>`
- `print_receipt()`：印出 `Order <order_id> completed. Total: $<amount>`

## RestaurantOrder（子類別）

- `RestaurantOrder(order_id, amount, restaurant_name)`：用 `super().__init__` 設定前兩個
- 覆寫 `process()`：先印 `Processing restaurant order: <restaurant_name>, amount: $<amount>`，再呼叫 `print_receipt()`

## GroceryOrder（子類別）

- `GroceryOrder(order_id, amount, store_name)`
- 覆寫 `process()`：先印 `Processing grocery order at <store_name>, amount: $<amount>`，再呼叫 `print_receipt()`

## DiscountHelper

- `DiscountHelper.apply_discount(amount, percent=None, fixed=None)`（`@staticmethod`）：
  - 給 `percent`：百分比折扣，回傳 `amount × (1 − percent/100)`
  - 給 `fixed`：固定金額折扣，回傳 `amount − fixed`，**不可低於 0**
  - 兩個都沒給：回傳原金額

## 範例

```python
o = RestaurantOrder("R1", 1200.0, "Pasta House")
o.process()
# Processing restaurant order: Pasta House, amount: $1200.0
# Order R1 completed. Total: $1200.0
DiscountHelper.apply_discount(1200.0, percent=10)   # 1080.0
DiscountHelper.apply_discount(1200.0, fixed=10)     # 1190.0
```

> 只要編輯 `solution.py`。起始檔已經放好空殼讓它能執行，你要把 `TODO` 補完；不要改類別與方法的名稱。
