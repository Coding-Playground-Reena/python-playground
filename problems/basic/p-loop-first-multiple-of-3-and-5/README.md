# 找第一個 3 和 5 的公倍數

> 對應課程：Python 程式設計 · Practice 29　｜　`p-loop-first-multiple-of-3-and-5`

請寫一個程式，輸入一個數值 n，從 **n 開始**（含 n）往上找出第一個同時能被 3 和 5 整除的數字，輸出 `Finding result: <數字>`。

## 範例

輸入（每行一筆）：

```
1
```

輸出：

```
Finding result: 15
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 寫法要求

- 使用迴圈（不要直接把結果 print 出來）

## 怎麼測

```bash
python -m judge.status p-loop-first-multiple-of-3-and-5   # 跑公開測資
pytest problems/basic/p-loop-first-multiple-of-3-and-5              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
