# 商品名稱排序

> 對應課程：Python 程式設計 · Practice 45　｜　`p-list-sort-products`

商品清單：

```python
products = ['iPhone', 'AirPods', 'macBook', 'iMac', 'appleWatch']
```

依下列條件排序並印出（前三項要建立**新清單**，第四項直接排序**原始清單**）：

1. 區分大小寫（升序）
2. 忽略大小寫（升序）
3. 忽略大小寫＋降序
4. 針對原始清單區分大小寫排序

```
Sorted list(1): ['AirPods', 'appleWatch', 'iMac', 'iPhone', 'macBook']
Sorted list(2): ['AirPods', 'appleWatch', 'iMac', 'iPhone', 'macBook']
Sorted list(3): ['macBook', 'iPhone', 'iMac', 'appleWatch', 'AirPods']
Sorted list(4): ['AirPods', 'appleWatch', 'iMac', 'iPhone', 'macBook']
```

## 範例

輸出：

```
Sorted list(1): ['AirPods', 'appleWatch', 'iMac', 'iPhone', 'macBook']
Sorted list(2): ['AirPods', 'appleWatch', 'iMac', 'iPhone', 'macBook']
Sorted list(3): ['macBook', 'iPhone', 'iMac', 'appleWatch', 'AirPods']
Sorted list(4): ['AirPods', 'appleWatch', 'iMac', 'iPhone', 'macBook']
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 sorted() 與 .sort()

## 怎麼測

```bash
python -m judge.status p-list-sort-products   # 跑公開測資
pytest problems/basic/p-list-sort-products              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
