# 長方形

建立 `Rectangle` 類別，記錄寬與高，並能計算面積與周長。

## 需求

- `Rectangle(width=0, height=0)`：建構元，`width`、`height` 預設都是 0，存成同名的屬性
- `calculate_area()`：回傳面積（寬 × 高）
- `calculate_perimeter()`：回傳周長（`2 × (寬 + 高)`）

## 範例

```python
r = Rectangle()
r.height = 15
r.width = 20
r.calculate_area()       # 300
r.calculate_perimeter()  # 70
Rectangle(3, 4).calculate_area()   # 12
```

> 只要編輯 `solution.py`。起始檔已經放好空殼讓它能執行，你要把 `TODO` 補完；不要改類別與方法的名稱。
