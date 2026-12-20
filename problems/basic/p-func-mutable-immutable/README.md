# 可變與不可變參數

> 對應課程：Python 程式設計 · Practice 62　｜　`p-func-mutable-immutable`

使用者有 `username`（str，不可變）與 `profile`（dict，可變）。請實作兩個函式：

- `change_username`：接收使用者名稱（str），把它改成 `"guest_user"`（可自行決定要不要回傳值）
- `update_profile`：接收個人資料（dict），新增 `"age": 30`（可自行決定要不要回傳值）

接著把兩個函式套用到下面的變數，再印出 `username` 與 `profile`：

```python
username = "Bob"
profile = {"email": "bob@example.com", "city": "Kaohsiung"}
```

想一想：為什麼 `username` 沒變、`profile` 卻多了 `age`？

## 範例

輸出：

```
Bob
{'email': 'bob@example.com', 'city': 'Kaohsiung', 'age': 30}
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 def 定義函式

## 怎麼測

```bash
python -m judge.status p-func-mutable-immutable   # 跑公開測資
pytest problems/basic/p-func-mutable-immutable              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
