# 客戶 JSON：載入與查詢

> 對應課程：Python 程式設計 · Practice 79　｜　`p-json-customers-query`

資料夾裡有 `customers.json`（格式：`{"customers": [{"id", "name", "active", "orders": [{"order_id", "total", …}]}]}`）。請：

1. **載入檔案**。檔案不存在就印出 `File not found.`；JSON 格式錯誤就印出 `Invalid JSON format.`，兩種情況都不再執行後面的步驟
2. 印出所有 `active` 為 `true` 的客戶 id 與 name
3. 計算每位客戶的**總消費金額**（所有訂單的 `total` 加總，從 `0.0` 開始加，並用 `round(…, 2)` 四捨五入到小數 2 位），印出每位客戶的 id 與總額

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

- 使用 json 模組與 try-except

## 怎麼測

```bash
python -m judge.status p-json-customers-query   # 跑公開測資
pytest problems/basic/p-json-customers-query              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
