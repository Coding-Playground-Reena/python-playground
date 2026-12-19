# 成績等級

> 對應課程：Python 程式設計 · Practice 11　｜　`p-cond-grade`

請撰寫一個程式，讓使用者輸入一個整數分數（0 ~ 100），然後根據分數輸出對應的成績等級：

| 分數 | 輸出 |
|---|---|
| 90 ~ 100 | `Level A` |
| 80 ~ 89 | `Level B` |
| 70 ~ 79 | `Level C` |
| 60 ~ 69 | `Level D` |
| 0 ~ 59 | `Level E` |

其他數值請輸出 `Input Error!`。

## 範例

輸入（每行一筆）：

```
30
```

輸出：

```
Level E
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 怎麼測

```bash
python -m judge.status p-cond-grade   # 跑公開測資
pytest problems/basic/p-cond-grade              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
