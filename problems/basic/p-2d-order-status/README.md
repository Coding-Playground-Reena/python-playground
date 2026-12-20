# 飲料店點餐狀態

> 對應課程：Python 程式設計 · Practice 51　｜　`p-2d-order-status`

老闆預期有 5 位顧客，建立一個 list 代表他們的點餐狀態，初始都是 `False`。

讓使用者輸入 **3 位**已點餐的顧客編號（1～5，三個編號不會重複），把對應狀態改成 `True`，最後印出：

```
Final order status: [True, False, True, False, True]
Total customers who ordered: 3
```

## 範例

輸入（每行一筆）：

```
1
3
5
```

輸出：

```
Final order status: [True, False, True, False, True]
Total customers who ordered: 3
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-2d-order-status   # 跑公開測資
pytest problems/basic/p-2d-order-status              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
