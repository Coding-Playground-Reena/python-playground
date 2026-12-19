# 1 到 N 的總和

> 對應課程：Python 程式設計 · Practice 35　｜　`p-loop-sum-1-to-n`

請使用者輸入一個正整數 N，用迴圈計算 1 到 N 的總和並顯示：`Sum is: <總和>`。

## 範例

輸入（每行一筆）：

```
100
```

輸出：

```
Sum is: 5050
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 寫法要求

- 使用迴圈（不要直接把結果 print 出來）

## 怎麼測

```bash
python -m judge.status p-loop-sum-1-to-n   # 跑公開測資
pytest problems/basic/p-loop-sum-1-to-n              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
