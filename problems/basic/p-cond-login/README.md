# 登入驗證

> 對應課程：Python 程式設計 · Practice 15　｜　`p-cond-login`

請撰寫一個程式，模擬簡單的使用者登入驗證。系統預設帳號為 `admin`，密碼為 `Secret123`。依序輸入帳號與密碼（各一行），並透過字串比較確認，有三種輸出：

- `Login successful.`
- `Incorrect password.`（帳號對、密碼錯）
- `Username not found.`（帳號錯）

## 範例

輸入（每行一筆）：

```
admin
Secret123
```

輸出：

```
Login successful.
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-cond-login   # 跑公開測資
pytest problems/basic/p-cond-login              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
