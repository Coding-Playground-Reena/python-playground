# 硬幣（繼承圓形）

`Coin`（硬幣）是一種 `Circle`（圓形），多了「面額」。

## Circle（父類別）

- 類別變數 `PI = 3.14`
- `Circle(radius=0.0)`：存成 `radius`
- `area()`：`PI × radius × radius`
- `describe()`：回傳 `radius=<半徑> area=<面積>`，例如 `radius=2.0 area=12.56`

## Coin（子類別）

- `Coin(radius=0.0, value=0)`：用 `super().__init__(...)` 設定半徑，自己多存 `value`
- 覆寫 `describe()`：回傳 `value=<面額> ` 加上父類別 `describe()` 的結果，例如 `value=5 radius=1.0 area=3.14`（要用 `super().describe()`，不要複製貼上）
- `total_value(coins)`：寫在類別外面的函式，回傳一串硬幣的面額總和

## 範例

```python
c = Coin(1.0, 5)
c.describe()   # "value=5 radius=1.0 area=3.14"
isinstance(c, Circle)   # True
```

> 只要編輯 `solution.py`。起始檔已經放好空殼讓它能執行，你要把 `TODO` 補完；不要改類別與方法的名稱。
