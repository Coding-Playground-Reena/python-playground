# 直角三角形判斷

> 對應課程：Python 程式設計 · Practice 10　｜　`p-cond-right-triangle`

請寫一個程式判斷輸入的三個數值是否可以組成一個直角三角形。

**輸入**：第一行為正整數 x，第二行為正整數 y，第三行為正整數 z，其中 0 <= x, y, z <= 100。

**輸出**：若可以組成直角三角形輸出 `Successful`，否則輸出 `Failed`。

> 三個數的輸入順序不一定由小到大。

## 範例

輸入（每行一筆）：

```
3
4
5
```

輸出：

```
Successful
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-cond-right-triangle   # 跑公開測資
pytest problems/basic/p-cond-right-triangle              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
