# 登入系統（顯示原因）

> 對應課程：Python 程式設計 · Assignment 03（follow-up）　｜　`p-asg-login`

延續登入系統（正確密碼 `12345`）。輸入同樣是三行：帳號是否有效、密碼、是否啟用雙重驗證。

可以登入時的輸出和上一題一樣；**不能登入時，在 `Login Failed` 之後要說明原因**：

- 帳號無效：`Account Error.`
- 密碼錯誤：`Password Error.`
- 兩者都有問題就兩行都印（帳號在前）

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
python -m judge.status p-asg-login   # 跑公開測資
pytest problems/basic/p-asg-login              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
