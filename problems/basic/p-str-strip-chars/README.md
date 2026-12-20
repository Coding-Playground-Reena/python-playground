# 去除空白並逐字印出

> 對應課程：Python 程式設計 · Practice 39-1　｜　`p-str-strip-chars`

輸入一段字串，先**去掉頭尾空白**，再用 for 迴圈把每個字元各印一行。

例如輸入 `  Hello!  ` → 依序印出 `H`、`e`、`l`、`l`、`o`、`!`。

## 範例

輸入（每行一筆）：

```
  Python!  
```

輸出：

```
P
y
t
h
o
n
!
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用 for 迴圈

## 怎麼測

```bash
python -m judge.status p-str-strip-chars   # 跑公開測資
pytest problems/basic/p-str-strip-chars              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
