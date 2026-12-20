# 早午餐點餐清單（防呆）

> 對應課程：Python 程式設計 · Practice 42 (follow-up)　｜　`p-list-breakfast-order-safe`

同上一題，多一個步驟（放在第 4 步之後、印出清單之前）：

5. 發現多加了一份 `"coffee"`，從清單中移除**第一個** `"coffee"`；如果清單裡沒有 `"coffee"`，**不要讓程式出錯**，印出 `Delete Error`
6. 印出目前訂單清單與總項目數

輸出順序：標題、`Ordered item`、`Removed item`、（必要時 `Delete Error`）、`Current order list`、`Total items`。

## 範例

輸入（每行一筆）：

```
salad
```

輸出：

```
== Breakfast Order System ==
Ordered item: salad
Removed item: toast
Delete Error
Current order list: ['juice', 'egg', 'salad']
Total items: 3
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 怎麼測

```bash
python -m judge.status p-list-breakfast-order-safe   # 跑公開測資
pytest problems/basic/p-list-breakfast-order-safe              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
