# 智慧販賣機

> 對應課程：Python 程式設計 · Practice 16　｜　`p-cond-vending-machine`

請撰寫一個程式，模擬智慧販賣機。依序輸入飲料代碼與投入金額（各一行）：

1. 判斷飲料代碼是否正確
2. 判斷投入金額是否足夠
3. 金額足夠就計算找零並完成購買；否則提示差額

| 代碼 | 飲料 | 價格 |
|---|---|---|
| A1 | Water | 20 |
| B2 | Soda | 35 |
| C3 | Juice | 45 |

輸出格式請看下面三個範例（買成功、金額不足、代碼錯誤）。

## 範例

輸入（每行一筆）：

```
B2
50
```

輸出：

```
You selected: Soda
Price: 35 dollar
Inserted: 50 dollar
Change: 15 dollar
Thank you for your purchase!
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-cond-vending-machine   # 跑公開測資
pytest problems/basic/p-cond-vending-machine              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
