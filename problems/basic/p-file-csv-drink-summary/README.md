# 飲料銷售統計（CSV）

> 對應課程：Python 程式設計 · Practice 77　｜　`p-file-csv-drink-summary`

飲料店每天把銷售紀錄存成 `orders.csv`（有標題列 `Drink,Quantity`）。請統計**每種飲料的總銷售數量**，寫到新的 `summary.csv`（標題列 `Drink,Total`，飲料依**第一次出現的順序**排列）：

```
# orders.csv           # summary.csv
Drink,Quantity         Drink,Total
Coffee,3               Coffee,7
Tea,5                  Tea,6
Juice,2                Juice,2
Coffee,4
Tea,1
```

程式不需要印任何東西。

## 範例

## 題目附的檔案

- `orders.csv`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用 open() 或 csv 模組

## 怎麼測

```bash
python -m judge.status p-file-csv-drink-summary   # 跑公開測資
pytest problems/basic/p-file-csv-drink-summary              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
