# 飲料點餐

> 對應課程：Python 程式設計 · Practice 12　｜　`p-cond-drink-menu`

請設計一個簡單的飲料點餐系統，讓使用者輸入一個數字代碼來選擇想要的飲料，輸出該飲料的名稱與價格；若輸入其他代碼，顯示 `Invalid Input!`。

| 代碼 | 飲料 | 價格 |
|---|---|---|
| 1 | Cola | 30 |
| 2 | Green Tea | 25 |
| 3 | Coffee | 40 |

## 範例

輸入（每行一筆）：

```
2
```

輸出：

```
You chose Green Tea, and the price is 25.
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-cond-drink-menu   # 跑公開測資
pytest problems/basic/p-cond-drink-menu              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
