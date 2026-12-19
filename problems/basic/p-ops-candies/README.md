# 分糖果

> 對應課程：Python 程式設計 · Practice 7　｜　`p-ops-candies`

你有一堆糖果要平均分給小朋友。請讓使用者輸入（各一行）：

- 總共有幾顆糖果（整數）
- 有幾位小朋友（整數）

請輸出「每位小朋友可以分到幾顆」以及「最後剩下幾顆糖果」。

## 範例

輸入（每行一筆）：

```
17
5
```

輸出：

```
Each child gets 3 candies.
2 candies are left over.
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 怎麼測

```bash
python -m judge.status p-ops-candies   # 跑公開測資
pytest problems/basic/p-ops-candies              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
