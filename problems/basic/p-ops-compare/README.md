# 比較運算

> 對應課程：Python 程式設計 · Practice 9　｜　`p-ops-compare`

請寫一段程式，輸入兩個整數 x 與 y（各一行），透過比較運算，依序印出比較結果（`True` / `False`，各一行）：

1. x 是否大於 y
2. x 是否等於 y
3. x 是否小於等於 y

## 範例

輸入（每行一筆）：

```
5
8
```

輸出：

```
False
False
True
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 怎麼測

```bash
python -m judge.status p-ops-compare   # 跑公開測資
pytest problems/basic/p-ops-compare              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
