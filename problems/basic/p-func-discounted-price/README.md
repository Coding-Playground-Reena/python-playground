# 書店折扣後價格

> 對應課程：Python 程式設計 · Practice 69　｜　`p-func-discounted-price`

實作函式 `calculate_discounted_price(price, discount, tax_rate)`：

- `price`：原價（float）
- `discount`：折扣率（float），例如 `0.2` 表示 8 折
- `tax_rate`：稅率（float），例如 `0.05` 表示 5%

回傳**折扣後再加稅**的最終價格（float）。例如原價 1000、折扣 0.2、稅率 0.05 → 800 → 840.0。

```
840.0
495.0
1260.0
```

## 範例

輸出：

```
840.0
495.0
1260.0
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 def 定義函式
- 函式用 return 回傳結果

## 怎麼測

```bash
python -m judge.status p-func-discounted-price   # 跑公開測資
pytest problems/basic/p-func-discounted-price              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
