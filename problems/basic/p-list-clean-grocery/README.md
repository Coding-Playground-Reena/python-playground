# 整理購物清單

> 對應課程：Python 程式設計 · Practice 40　｜　`p-list-clean-grocery`

顧客提供的清單：

```python
raw_list = ["apple", "banana", " milk", "egg", "tofu", "cheese "]
```

1. 用 list **切片**建立只包含前 4 項的新清單 `new_list`
2. 把 `new_list` 的第 2 項（banana）改成 `"grape"`
3. 把原始清單中頭尾有空白的項目整理乾淨（`" milk"` → `"milk"`）

印出：

```
New list: ['apple', 'grape', ' milk', 'egg']
Cleaned original list: ['apple', 'banana', 'milk', 'egg', 'tofu', 'cheese']
```

## 範例

輸出：

```
New list: ['apple', 'grape', ' milk', 'egg']
Cleaned original list: ['apple', 'banana', 'milk', 'egg', 'tofu', 'cheese']
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用切片

## 怎麼測

```bash
python -m judge.status p-list-clean-grocery   # 跑公開測資
pytest problems/basic/p-list-clean-grocery              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
