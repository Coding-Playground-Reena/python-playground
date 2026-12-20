# 活動訂票系統

> 對應課程：Python 程式設計 · Practice（活動訂票系統）　｜　`p-loop-ticket-booking`

請設計一個活動訂票系統：活動共有 **50 張**票，讓使用者持續購票。每次詢問 `How many tickets would you like to buy?`：

- 輸入 `0`：結束程式
- 負數：印出 `Invalid number of tickets`，重新輸入
- 超過 4 張：印出 `You can only buy up to 4 tickets per transaction`，重新輸入
- 大於剩餘票數：印出 `Not enough tickets remaining`，重新輸入
- 購買成功，依張數計價：

| 購買張數 | 單價 |
|---|---|
| 1 張 | $100 |
| 2 張 | $95 |
| 3 張 | $90 |
| 4 張 | $85 |

  印出：`Purchased X tickets`、`Price per ticket: $X`、`Total cost: $X`、`Remaining tickets: X`
- 票售完：印出 `Sold out` 並結束

結束時（輸入 0）依序印出：`Program Finished`、`Total tickets sold: X`、`Remaining tickets: X`、`Total revenue: $X`。

## 範例

輸入（每行一筆）：

```
-2
6
3
4
50
1
0
```

輸出：

```
Invalid number of tickets
You can only buy up to 4 tickets per transaction
Purchased 3 tickets
Price per ticket: $90
Total cost: $270
Remaining tickets: 47
Purchased 4 tickets
Price per ticket: $85
Total cost: $340
Remaining tickets: 43
Not enough tickets remaining
Purchased 1 tickets
Price per ticket: $100
Total cost: $100
Remaining tickets: 42
Program Finished
Total tickets sold: 8
Remaining tickets: 42
Total revenue: $710
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 怎麼測

```bash
python -m judge.status p-loop-ticket-booking   # 跑公開測資
pytest problems/basic/p-loop-ticket-booking              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
