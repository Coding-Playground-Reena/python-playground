# 客戶 JSON：統計並寫出 JSON

> 對應課程：Python 程式設計 · Practice 80　｜　`p-json-customers-stats`

延續上一題（同一份 `customers.json`，同樣的載入與錯誤處理、同樣的 (1)(2)(3) 輸出），再多做兩件事：

- 把啟用中的客戶寫到 `active_customers.json`：`[{"id": "C001", "name": "Alice Johnson"}, ...]`（依原本順序）
- 統計後寫到 `global_stats.json`：
  - `total_customers`：客戶總數
  - `customers_with_orders`：至少有一筆訂單的客戶數
  - `orders_count`：訂單總數
  - `average_order_amount_gt0`：所有 `total > 0` 的訂單的平均金額，`round(…, 2)`；沒有這種訂單就是 `0.0`

```json
{
  "total_customers": 4,
  "customers_with_orders": 3,
  "orders_count": 6,
  "average_order_amount_gt0": 62.5
}
```

檔案不存在或格式錯誤時只印錯誤訊息，不產生這兩個檔案。

## 範例

輸出：

```
=== (1) Load JSON done ===
Loaded customers: 4
=== (2) Active customers (id, name) ===
- C001 | Alice Johnson
- C003 | Charlie Chen
- C004 | Dana Wu
=== (3) Total spent per customer ===
- C001: 99.49
- C002: 0.0
- C003: 163.0
- C004: 49.99
```

## 題目附的檔案

- `customers.json`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用 json 模組寫檔與 try-except

## 怎麼測

```bash
python -m judge.status p-json-customers-stats   # 跑公開測資
pytest problems/basic/p-json-customers-stats              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
