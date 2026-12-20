# 更新餐廳菜單

> 對應課程：Python 程式設計 · Practice 44-1　｜　`p-list-menu-update`

菜單：`menu = ["Fried Rice", "Beef Noodles", "Pancakes"]`。依序處理：

1. 新菜 `"Grilled Chicken"` 加到最後面
2. `"Pancakes"` 太甜，從菜單移除
3. `"Beef Noodles"` 改名為 `"Beef Noodles (Premium)"`
4. `"Tomato Soup"` 放在最前面
5. 先檢查有沒有 `"Sushi"`，有的話才移除

最後印出：

```
Updated menu: ['Tomato Soup', 'Fried Rice', 'Beef Noodles (Premium)', 'Grilled Chicken']
```

## 範例

輸出：

```
Updated menu: ['Tomato Soup', 'Fried Rice', 'Beef Noodles (Premium)', 'Grilled Chicken']
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 append / insert / remove 與 in 檢查

## 怎麼測

```bash
python -m judge.status p-list-menu-update   # 跑公開測資
pytest problems/basic/p-list-menu-update              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
