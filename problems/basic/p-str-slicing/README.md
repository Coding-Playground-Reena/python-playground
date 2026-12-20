# 字串取字與切片

> 對應課程：Python 程式設計 · Practice 39　｜　`p-str-slicing`

輸入一段字串（長度至少 4），依序印出（各一行）：

1. 第一個字元
2. 最後一個字元
3. 前三個字元
4. 最後四個字元
5. 整個字串倒序

```
Python is fun!
P
!
Pyt
fun!
!nuf si nohtyP
```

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
python -m judge.status p-str-slicing   # 跑公開測資
pytest problems/basic/p-str-slicing              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
