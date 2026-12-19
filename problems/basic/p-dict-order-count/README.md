# 點餐字典：統計次數

> 對應課程：Python 程式設計 · Practice 55 (follow-up)　｜　`p-dict-order-count`

輸入一串商品名稱（以逗號分隔，沒有空白）。用字典 `order_dict` 記錄每項商品出現的次數，最後**依輸入順序**印出：

```
Please enter order list: apple,banana,apple,orange,banana,banana
Order summary:
apple: 2
banana: 3
orange: 1
```

## 範例

輸入（每行一筆）：

```
apple,banana,apple,orange,banana,banana
```

輸出：

```
Order summary:
apple: 2
banana: 3
orange: 1
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 寫法要求

- 使用字典

## 怎麼測

```bash
python -m judge.status p-dict-order-count   # 跑公開測資
pytest problems/basic/p-dict-order-count              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
