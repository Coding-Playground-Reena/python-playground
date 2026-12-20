# 找下一個質數

> 對應課程：Python 程式設計 · Practice 30　｜　`p-loop-next-prime`

請讓使用者輸入一個大於 1 的整數 n，接著從 **n+1** 開始往上找，找出第一個質數並印出，格式 `Finding result: <質數>`。

（質數：只能被 1 和自己整除的自然數，且大於 1）

## 範例

輸入（每行一筆）：

```
10
```

輸出：

```
Finding result: 11
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用迴圈（不要直接把結果 print 出來）

## 怎麼測

```bash
python -m judge.status p-loop-next-prime   # 跑公開測資
pytest problems/basic/p-loop-next-prime              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
