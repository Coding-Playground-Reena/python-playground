# 累加 k × (k+1)

> 對應課程：Python 程式設計 · Practice 22（1）　｜　`p-loop-sum-k-times-next`

輸入正整數 n，計算 `1 × 2 + 2 × 3 + 3 × 4 + … + n × (n + 1)`，只印出結果的數字。

## 範例

輸入（每行一筆）：

```
3
```

輸出：

```
20
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 寫法要求

- 使用迴圈（不要直接把結果 print 出來）

## 怎麼測

```bash
python -m judge.status p-loop-sum-k-times-next   # 跑公開測資
pytest problems/basic/p-loop-sum-k-times-next              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
