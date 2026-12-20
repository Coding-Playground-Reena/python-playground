# 點餐字典：新增商品

> 對應課程：Python 程式設計 · Practice 55　｜　`p-dict-order-add`

`order_dict` 已有 `apple: 2`、`banana: 4`、`orange: 1`（key 是商品名稱、value 是數量）。

輸入一個商品名稱：已經有的數量 **+1**，沒有的就新增（數量 1）。最後印出整個字典：

```
Please enter your order: apple
Order summary: {'apple': 3, 'banana': 4, 'orange': 1}
```

## 範例

輸入（每行一筆）：

```
apple
```

輸出：

```
Order summary: {'apple': 3, 'banana': 4, 'orange': 1}
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用字典

## 怎麼測

```bash
python -m judge.status p-dict-order-add   # 跑公開測資
pytest problems/basic/p-dict-order-add              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
