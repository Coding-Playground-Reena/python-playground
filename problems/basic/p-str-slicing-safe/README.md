# 字串取字與切片（防呆）

> 對應課程：Python 程式設計 · Practice 39 (follow-up)　｜　`p-str-slicing-safe`

同上一題，但輸入的字串可能很短（長度 1～3 也要正常運作，不能出現 IndexError）。

- 前三個字元：字串不足三個字元時，印出整個字串
- 最後四個字元：字串不足四個字元時，印出整個字串

輸入至少會有 1 個字元。

## 範例

輸入（每行一筆）：

```
Python is fun!
```

輸出：

```
P
!
Pyt
fun!
!nuf si nohtyP
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用切片（[:]）

## 怎麼測

```bash
python -m judge.status p-str-slicing-safe   # 跑公開測資
pytest problems/basic/p-str-slicing-safe              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
