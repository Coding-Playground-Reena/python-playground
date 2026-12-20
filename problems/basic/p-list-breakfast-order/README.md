# 早午餐點餐清單

> 對應課程：Python 程式設計 · Practice 42　｜　`p-list-breakfast-order`

初始清單：`order_list = ["toast", "coffee", "egg"]`。依序處理：

1. 輸入一個餐點，加到訂單**最後面**
2. 把 `"juice"` 加到**最前面**
3. 第 3 項缺貨，從訂單中移除
4. 第 2 項被取消，移除並印出取消的內容
5. 印出目前訂單清單與總項目數

```
== Breakfast Order System ==
Ordered item: salad
Removed item: toast
Current order list: ['juice', 'egg', 'salad']
Total items: 3
```

## 範例

輸入（每行一筆）：

```
salad
```

輸出：

```
== Breakfast Order System ==
Ordered item: salad
Removed item: toast
Current order list: ['juice', 'egg', 'salad']
Total items: 3
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-list-breakfast-order   # 跑公開測資
pytest problems/basic/p-list-breakfast-order              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
