# 行動支付折扣

> 對應課程：Python 程式設計 · Practice 17　｜　`p-cond-mobile-discount`

你是一間超商的收銀員，顧客買東西後會告訴你付款方式，請判斷是否提供折扣：

- 付款方式為「行動支付」（Mobile Pay）：享 **9 折**
- 其他（現金、信用卡等，Others）：不打折

依序輸入（各一行）：商品價格（整數）、是否行動支付（`True` / `False`）。請計算實付金額並印出付款方式與金額。

## 範例

輸入（每行一筆）：

```
1000
True
```

輸出：

```
Payment Type: Mobile Pay
Actual Price: 900 dollars
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-cond-mobile-discount   # 跑公開測資
pytest problems/basic/p-cond-mobile-discount              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
