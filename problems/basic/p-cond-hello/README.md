# 字串比對：hello

> 對應課程：Python 程式設計 · Practice 14　｜　`p-cond-hello`

請撰寫一個程式，讓使用者輸入一個單字。如果該單字為 `hello`（**區分大小寫**），則輸出 `You said hello!`；否則輸出 `Wrong word.`。

## 範例

輸入（每行一筆）：

```
hello
```

輸出：

```
You said hello!
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 怎麼測

```bash
python -m judge.status p-cond-hello   # 跑公開測資
pytest problems/basic/p-cond-hello              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
