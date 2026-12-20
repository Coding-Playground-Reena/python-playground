# 安全機關門

> 對應課程：Python 程式設計 · Assignment 05　｜　`p-asg-access-code`

秘密特務要進入實驗室，必須猜中通行碼 `42`，**最多可以猜 3 次**。每次猜之前，用 `input()` 顯示提示 `Please guess the access code: `，輸入一個整數：

- 猜錯（還有機會）：輸出 `Incorrect code. Try again.`
- 猜中：輸出 `Access granted. Welcome, agent.`，程式結束
- 第三次還是猜錯：輸出 `Access denied. Security lockdown initiated.`，程式結束（這時**不要**再印 Incorrect）

## 範例

輸入（每行一筆）：

```
20
33
42
```

輸出：

```
Incorrect code. Try again.
Incorrect code. Try again.
Access granted. Welcome, agent.
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 怎麼測

```bash
python -m judge.status p-asg-access-code   # 跑公開測資
pytest problems/basic/p-asg-access-code              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
