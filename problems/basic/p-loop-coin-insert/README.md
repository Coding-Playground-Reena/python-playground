# 投幣到 20 元

> 對應課程：Python 程式設計 · Practice 38　｜　`p-loop-coin-insert`

請設計一個簡易投幣程式：

- 每次輸入投入金額（只能是 `1`、`5`、`10`）
- 若是其他金額，印出 `Invalid coin.` 並重新輸入（不計入次數）
- 累積金額**達到 20 元以上**就停止，印出 `Total amount: <總金額>` 與 `Coins inserted: <投幣次數>`

## 範例

輸入（每行一筆）：

```
3
5
10
5
```

輸出：

```
Invalid coin.
Total amount: 20
Coins inserted: 3
```

## 怎麼測

```bash
python -m judge.status p-loop-coin-insert   # 跑公開測資
pytest problems/basic/p-loop-coin-insert              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
