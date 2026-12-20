# 販賣機（投幣與購買）

> 對應課程：Python 程式設計 · Practice 38（follow-up）　｜　`p-loop-vending-machine`

請模擬一台販賣機：

**投幣階段**
- 一次只能投 `10`、`20` 或 `50` 元；其他金額印出 `Invalid coin. Try again.` 並重新輸入（不計入次數）
- 每投一次有效的幣，印出 `Balance: $<目前餘額>`
- 投滿 **3 次有效的幣**後，印出 `Coin input finished. Total: $<總額>`

**購買階段**（飲料每瓶 $25，可買多瓶）
- 輸入 `buy`：餘額足夠就扣款並印出 `Purchased one drink. Remaining: $<餘額>`；不足則印出 `Not enough money.`
- 輸入 `cancel`：印出 `Transaction cancelled. Returning $<餘額>` 並結束

## 範例

輸入（每行一筆）：

```
5
20
50
10
buy
buy
buy
buy
cancel
```

輸出：

```
Invalid coin. Try again.
Balance: $20
Balance: $70
Balance: $80
Coin input finished. Total: $80
Purchased one drink. Remaining: $55
Purchased one drink. Remaining: $30
Purchased one drink. Remaining: $5
Not enough money.
Transaction cancelled. Returning $5
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 怎麼測

```bash
python -m judge.status p-loop-vending-machine   # 跑公開測資
pytest problems/basic/p-loop-vending-machine              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
