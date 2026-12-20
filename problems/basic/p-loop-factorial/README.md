# 階乘 n!

> 對應課程：Python 程式設計 · Practice 21　｜　`p-loop-factorial`

計算 n! 的值（例如 6! = 1 × 2 × 3 × … × 6）。輸入 n（正整數），輸出 `n! = <結果>`。

請用迴圈計算，**不要**使用 `math.factorial`。

## 範例

輸入（每行一筆）：

```
6
```

輸出：

```
n! = 720
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用迴圈（不要直接把結果 print 出來）
- 不使用 import（自己用迴圈算）

## 怎麼測

```bash
python -m judge.status p-loop-factorial   # 跑公開測資
pytest problems/basic/p-loop-factorial              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
