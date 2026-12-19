# 登入系統（基本）

> 對應課程：Python 程式設計 · Assignment 03　｜　`p-asg-login-basic`

簡易登入系統，正確密碼是 `12345`。依序輸入三行：**帳號是否有效**（`True`／`False`）、**密碼**（整數）、**是否啟用雙重驗證**（`True`／`False`）。

- 帳號無效，或密碼錯誤 → 不能登入
- 其餘可以登入；若可以登入且有啟用雙重驗證，要多提醒一行

輸出：

- 可以登入：`Login Successful`（有啟用雙重驗證再加一行 `Please complete two-factor authentication.`）
- 不能登入：`Login Failed`

## 範例

輸入（每行一筆）：

```
True
12345
True
```

輸出：

```
Login Successful
Please complete two-factor authentication.
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 怎麼測

```bash
python -m judge.status p-asg-login-basic   # 跑公開測資
pytest problems/basic/p-asg-login-basic              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
