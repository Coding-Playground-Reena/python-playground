# 密碼輸入（三次機會）

> 對應課程：Python 程式設計 · Practice 28　｜　`p-loop-password-3-tries`

請撰寫一個程式，模擬密碼輸入系統（預設密碼：`1234`），使用者有**三次**輸入機會：

- 密碼錯誤：再次出現提示 `Please input the password: ` 讓使用者重新輸入
- 三次都錯：印出 `Password entered more than three times!` 並結束程式
- 輸入正確：印出 `Password Correct. Welcome to the system!`

## 範例

輸入（每行一筆）：

```
1111
2222
0000
```

輸出：

```
Password entered more than three times!
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-loop-password-3-tries   # 跑公開測資
pytest problems/basic/p-loop-password-3-tries              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
