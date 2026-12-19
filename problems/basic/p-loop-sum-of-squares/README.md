# a 到 b 的平方和

> 對應課程：Python 程式設計 · Practice 23　｜　`p-loop-sum-of-squares`

請撰寫一個程式，輸入兩個整數 a、b（各一行，a ≤ b），計算 a 到 b 之間（**含**）所有整數的平方值總和，輸出 `result = <總和>`。

## 範例

輸入（每行一筆）：

```
3
5
```

輸出：

```
result = 50
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 寫法要求

- 使用迴圈（不要直接把結果 print 出來）

## 怎麼測

```bash
python -m judge.status p-loop-sum-of-squares   # 跑公開測資
pytest problems/basic/p-loop-sum-of-squares              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
