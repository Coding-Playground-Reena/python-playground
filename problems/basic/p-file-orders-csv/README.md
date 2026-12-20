# 咖啡廳訂單檔

> 對應課程：Python 程式設計 · Practice 76　｜　`p-file-orders-csv`

資料夾裡有 `orders.csv`（第一列是標題 `Name,Quantity`，之後每行 `飲料,杯數`）。請把下面幾個功能都寫成**函式**：

1. 讀取 `orders.csv`，逐行印出 `Drink: Latte, Quantity: 2`
2. 計算並印出總杯數 `Total drink: 25`
3. 讓使用者輸入一筆新訂單（一行，格式 `飲料名稱 杯數`，例如 `Latte 3` 或 `Flat White 2`）
4. 加進字典：飲料已經有就**累加**杯數，沒有就新增在最後面
5. 把字典寫回 `orders.csv`（維持原本的格式，**標題列也要保留**），印出 `File written successful.`

```
Drink: Latte, Quantity: 2
...
Total drink: 25
new order = Latte 3
File written successful.
```
（`orders.csv` 更新後標題列不變，Latte 那一行變成 `Latte,5`）

## 範例

輸入（每行一筆）：

```
Latte 3
```

輸出：

```
Drink: Latte, Quantity: 2
Drink: Americano, Quantity: 3
Drink: Cappuccino, Quantity: 1
Drink: Mocha, Quantity: 4
Drink: Espresso, Quantity: 5
Drink: Macchiato, Quantity: 2
Drink: Flat White, Quantity: 3
Drink: Cold Brew, Quantity: 2
Drink: Affogato, Quantity: 1
Drink: Irish Coffee, Quantity: 2
Total drink: 25
File written successful.
```

## 題目附的檔案

- `orders.csv`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用函式

## 怎麼測

```bash
python -m judge.status p-file-orders-csv   # 跑公開測資
pytest problems/basic/p-file-orders-csv              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
