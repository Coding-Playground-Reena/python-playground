# 商品總價與平均

> 對應課程：Python 程式設計 · Practice 6　｜　`p-ops-price-summary`

請撰寫一個 Python 程式，讓使用者輸入三個商品的價格（整數，各一行），然後計算並輸出：

- 三個商品的總價
- 三個商品的平均價格（保留兩位小數）

## 範例

輸入（每行一筆）：

```
100
250
150
```

輸出：

```
Total Price: 500
Average Price: 166.67
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-ops-price-summary   # 跑公開測資
pytest problems/basic/p-ops-price-summary              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
