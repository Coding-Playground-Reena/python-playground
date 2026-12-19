# 圓形（封裝）

`Circle` 的半徑不可以是負數，所以不讓外部直接亂改，要透過方法設定。

## 需求

- 類別變數 `PI = 3.14`（所有圓共用）
- `Circle(radius=0.0)`：建構元。半徑用 `set_radius` 的規則設定（所以負數會被忽略，半徑維持 0.0）
- `set_radius(r)`：`r >= 0` 才設定，負數就**什麼都不做**
- `get_radius()`：回傳半徑
- `area()`：`PI × 半徑 × 半徑`
- `show_area()`：印出兩行 `radius = 4.0` 與 `area = 50.24`

## 範例

```python
c = Circle()
c.set_radius(4.0)
c.show_area()
# radius = 4.0
# area = 50.24
c.set_radius(-1)     # 被忽略
c.get_radius()       # 4.0
```

> 只要編輯 `solution.py`。起始檔已經放好空殼讓它能執行，你要把 `TODO` 補完；不要改類別與方法的名稱。
