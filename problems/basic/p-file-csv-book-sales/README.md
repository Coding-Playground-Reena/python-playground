# 書店銷售統計（CSV）

> 對應課程：Python 程式設計 · Practice 78　｜　`p-file-csv-book-sales`

書店每天把銷售紀錄存成 `books.csv`（標題列 `Title,Author,Price,Quantity`）。請計算**每本書的總銷售金額**（Price × Quantity，同一本書加總），輸出到 `sales_summary.csv`（標題列 `Title,Author,Total Sales`，依**第一次出現的順序**；同書名但不同作者算不同的書）：

```
Title,Author,Total Sales
Python Basics,Tom Wang,2500
Data Science,Anna Lee,650
Machine Learning,David Chang,800
```

程式不需要印任何東西。

## 範例

## 題目附的檔案

- `books.csv`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用 open() 或 csv 模組

## 怎麼測

```bash
python -m judge.status p-file-csv-book-sales   # 跑公開測資
pytest problems/basic/p-file-csv-book-sales              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
