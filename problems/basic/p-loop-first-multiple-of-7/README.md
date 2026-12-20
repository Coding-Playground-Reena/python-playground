# 找第一個 7 的倍數

> 對應課程：Python 程式設計 · Practice 27　｜　`p-loop-first-multiple-of-7`

請寫一段程式，從使用者輸入的一串整數（**每行一個**）中，找出**第一個能被 7 整除的數字**，找到後就馬上停止讀取並印出：`The first number divisible by 7 is <數字>`。

## 範例

輸入（每行一筆）：

```
12
20
18
14
```

輸出：

```
The first number divisible by 7 is 14
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用 break 提早結束

## 怎麼測

```bash
python -m judge.status p-loop-first-multiple-of-7   # 跑公開測資
pytest problems/basic/p-loop-first-multiple-of-7              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
