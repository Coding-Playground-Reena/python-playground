# 登入狀態（全域變數）

> 對應課程：Python 程式設計 · Practice 65　｜　`p-func-global-login`

簡易登入系統用全域變數 `is_logged_in` 記錄是否已登入，預設 `False`。請撰寫：

- `check_status()`：印出 `Login status: True` 或 `Login status: False`
- `login()`：登入成功，把 `is_logged_in` 改成 `True`（要在函式裡**修改全域變數**）

```
Login status: False
Login status: True
```

## 範例

輸出：

```
Login status: False
Login status: True
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 def 定義函式
- 使用 global

## 怎麼測

```bash
python -m judge.status p-func-global-login   # 跑公開測資
pytest problems/basic/p-func-global-login              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
