# 圖形面積

## Shape（抽象類別，用 `abc.ABC`）

- `Shape(name)`：存成 `name`
- `@abstractmethod area()`：子類別一定要實作（所以不能直接建立 `Shape` 的物件）
- `describe()`：**不是**抽象的，回傳 `<name> area=<面積，小數 2 位>`，例如 `Circle area=12.57`（用 `f"{x:.2f}"`）。它呼叫 `self.area()`，所以每個子類別自動有正確的說明文字。

## 子類別

- `Circle(radius)`：名稱 `"Circle"`，面積 `π × r²`（用 `math.pi`）
- `Rectangle(width, height)`：名稱 `"Rectangle"`
- `Triangle(base, height)`：名稱 `"Triangle"`，面積 `base × height / 2`

## 函式（寫在類別外面）

- `total_area(shapes)`：所有圖形面積加總
- `largest(shapes)`：面積最大的（有並列取先出現的）；空串列回傳 `None`

> 只要編輯 `solution.py`。起始檔已經放好空殼讓它能執行，你要把 `TODO` 補完；不要改類別與方法的名稱。
