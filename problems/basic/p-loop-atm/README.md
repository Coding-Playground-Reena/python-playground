# 提款機系統

> 對應課程：Python 程式設計 · Practice 37（follow-up）　｜　`p-loop-atm`

請設計一個簡易「提款機系統」，分兩個階段：

**階段一：密碼驗證**（正確密碼 `1234`，最多 3 次）
- 正確：印出 `Login successful`，進入階段二
- 錯誤：印出 `Wrong password, X tries left`（X 為剩餘次數）
- 三次都錯：印出 `Account locked` 並結束

**階段二：提款**（初始餘額 $1000，用 while 迴圈反覆輸入提款金額）
- 輸入 `0`：印出 `Transaction complete. Remaining balance: $<餘額>` 並結束
- 負數：印出 `Invalid amount.`，用 `continue`
- 超過餘額：印出 `Insufficient funds.`，用 `continue`
- 否則提款並印出 `Withdrawn $<金額>. Remaining balance: $<餘額>`

## 範例

輸入（每行一筆）：

```
1111
0000
1234
500
600
-20
500
0
```

輸出：

```
Wrong password, 2 tries left
Wrong password, 1 tries left
Login successful
Withdrawn $500. Remaining balance: $500
Insufficient funds.
Invalid amount.
Withdrawn $500. Remaining balance: $0
Transaction complete. Remaining balance: $0
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用 while 迴圈
- 使用 continue

## 怎麼測

```bash
python -m judge.status p-loop-atm   # 跑公開測資
pytest problems/basic/p-loop-atm              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
