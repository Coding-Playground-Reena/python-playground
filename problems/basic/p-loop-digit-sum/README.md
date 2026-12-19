# 位數總和

> 對應課程：Python 程式設計 · Practice 25　｜　`p-loop-digit-sum`

請輸入一個正整數，例如 `7385`，程式要計算並印出每個位數的總和（7 + 3 + 8 + 5 = 23），輸出 `Digit Sum = <總和>`。

## 範例

輸入（每行一筆）：

```
7385
```

輸出：

```
Digit Sum = 23
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 寫法要求

- 使用迴圈（不要直接把結果 print 出來）

## 怎麼測

```bash
python -m judge.status p-loop-digit-sum   # 跑公開測資
pytest problems/basic/p-loop-digit-sum              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
