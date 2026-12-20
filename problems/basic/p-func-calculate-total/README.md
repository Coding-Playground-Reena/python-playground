# 購物車結帳與折扣

> 對應課程：Python 程式設計 · Practice 64　｜　`p-func-calculate-total`

實作函式 `calculate_total(cart)`：`cart` 是 list，每個元素是商品價格（int 或 float）。

1. 加總所有價格
2. 依總金額套用折扣：滿 1000（含）打 9 折、滿 500（含）打 95 折、未滿 500 不打折
3. 回傳**保留到小數點後 2 位**的字串，例如 `"450.00"`

```
Final price (cart1): 450.00
Final price (cart2): 617.50
Final price (cart3): 1170.00
```

## 範例

輸出：

```
Final price (cart1): 450.00
Final price (cart2): 617.50
Final price (cart3): 1170.00
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 def 定義函式
- 函式用 return 回傳結果

## 怎麼測

```bash
python -m judge.status p-func-calculate-total   # 跑公開測資
pytest problems/basic/p-func-calculate-total              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
