# 購物車：重複輸入就移除

> 對應課程：Python 程式設計 · Practice 44　｜　`p-list-toggle-cart`

從空的購物清單開始，連續輸入 **5 次**商品名稱：

- 商品還沒在清單裡 → 加到最後面
- 商品已經在清單裡 → 把它移除（代表改變主意）

最後印出最終清單與商品總數：

```
Final shopping cart: ['milk']
Total 1 product(s).
```

## 範例

輸入（每行一筆）：

```
apple
banana
apple
milk
banana
```

輸出：

```
Final shopping cart: ['milk']
Total 1 product(s).
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-list-toggle-cart   # 跑公開測資
pytest problems/basic/p-list-toggle-cart              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
