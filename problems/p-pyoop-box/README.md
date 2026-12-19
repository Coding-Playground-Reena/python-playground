# 盒子（傳遞物件）

把物件傳進函式，函式裡面改它，外面看到的物件也會跟著變（因為傳的是同一個物件）。

## Box

- `Box(value)`
- `get_value()`、`set_value(value)`

## 函式（寫在類別外面）

- `change_box(b, new_value)`：把盒子 `b` 的值改成 `new_value`，**回傳改之前的值**
- `reset_all(boxes, value)`：把串列裡每個盒子的值都設成 `value`
- `swap_values(a, b)`：交換兩個盒子裡的值（盒子本身不交換，只交換裡面的值）

## 範例

```python
b = Box(100)
change_box(b, 999)   # 回傳 100
b.get_value()        # 999
```

> 只要編輯 `solution.py`。起始檔已經放好空殼讓它能執行，你要把 `TODO` 補完；不要改類別與方法的名稱。
