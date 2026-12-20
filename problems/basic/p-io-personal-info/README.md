# 個人資訊（輸入）

> 對應課程：Python 程式設計 · Practice 4　｜　`p-io-personal-info`

請撰寫一個程式，能夠從使用者輸入以下個人資訊（依序：姓名、年齡、身高、是否為學生，各一行），並完整地輸出結果。請正確宣告所需的變數並使用適當的資料型別儲存資料。

程式一開始要先印出歡迎訊息。

## 範例

輸入（每行一筆）：

```
Alice
21
172.5
true
```

輸出：

```
== Student Alice’s Report ==
Age: 21
Height: 172.5 cm
Student Identity: true
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-io-personal-info   # 跑公開測資
pytest problems/basic/p-io-personal-info              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
