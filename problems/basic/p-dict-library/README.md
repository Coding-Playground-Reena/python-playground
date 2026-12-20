# 圖書館書籍管理

> 對應課程：Python 程式設計 · Practice 57　｜　`p-dict-library`

請設計簡易的書籍管理：

1. 新增書籍 `Python Basics`（庫存 3 本）、`Data Science`（庫存 5 本）
2. 查詢 `AI Guide` 是否存在
3. 查詢 `Python Basics` 的庫存
4. 顯示所有書名（用 `keys()`）
5. 顯示所有書名與庫存（用 `items()`）
6. 顯示書籍總數

```
Is 'AI Guide' exists? False
Quantity of 'Python Basics': 3
Total book names: ['Python Basics', 'Data Science']
Total books in stock: [('Python Basics', 3), ('Data Science', 5)]
How many books? 2
```

## 範例

輸出：

```
Is 'AI Guide' exists? False
Quantity of 'Python Basics': 3
Total book names: ['Python Basics', 'Data Science']
Total books in stock: [('Python Basics', 3), ('Data Science', 5)]
How many books? 2
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用字典
- 使用 keys() 與 items()

## 怎麼測

```bash
python -m judge.status p-dict-library   # 跑公開測資
pytest problems/basic/p-dict-library              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
