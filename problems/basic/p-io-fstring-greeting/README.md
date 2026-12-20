# f-string 問候

> 對應課程：Python 程式設計 · Practice 5（f-string）　｜　`p-io-fstring-greeting`

請寫一段 Python 程式碼，要求使用者輸入他的名字與年齡（各一行），然後使用 f-string 印出以下格式的訊息：

`Hello [名字], you are [年齡] years old now. You will be [年齡+1] years old next year.`

## 範例

輸入（每行一筆）：

```
Alice
20
```

輸出：

```
Hello Alice, you are 20 years old now. You will be 21 years old next year.
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用 f-string 組出訊息

## 怎麼測

```bash
python -m judge.status p-io-fstring-greeting   # 跑公開測資
pytest problems/basic/p-io-fstring-greeting              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
