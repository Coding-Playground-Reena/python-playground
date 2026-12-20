# 二維資料排序

> 對應課程：Python 程式設計 · Practice 53　｜　`p-2d-sort-products`

產品資料：

```python
products = [["Laptop", 1200], ["Smartphone", 800], ["Tablet", 400], ["Headphones", 150]]
```

用 **lambda** 作為排序的 key，分別依「產品名稱的字母順序」與「價格」由小到大排序並印出：

```
Sorted by product name:
[['Headphones', 150], ['Laptop', 1200], ['Smartphone', 800], ['Tablet', 400]]
Sorted by product price:
[['Headphones', 150], ['Tablet', 400], ['Smartphone', 800], ['Laptop', 1200]]
```

## 範例

輸出：

```
Sorted by product name:
[['Headphones', 150], ['Laptop', 1200], ['Smartphone', 800], ['Tablet', 400]]
Sorted by product price:
[['Headphones', 150], ['Tablet', 400], ['Smartphone', 800], ['Laptop', 1200]]
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 lambda 排序

## 怎麼測

```bash
python -m judge.status p-2d-sort-products   # 跑公開測資
pytest problems/basic/p-2d-sort-products              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
