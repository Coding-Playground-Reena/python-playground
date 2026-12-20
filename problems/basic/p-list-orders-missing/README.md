# 午餐訂餐統計

> 對應課程：Python 程式設計 · Practice 48　｜　`p-list-orders-missing`

資料：`orders = [True, None, False, True, None, True, False]`（True 已訂、False 沒訂、None 尚未填寫）。

印出尚未填寫的位置（索引）與三種人數：

```
Missing responses at index: 1, 4
Ordered lunch: 3
Did not order lunch: 2
No response: 2
```

## 範例

輸出：

```
Missing responses at index: 1, 4
Ordered lunch: 3
Did not order lunch: 2
No response: 2
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 怎麼測

```bash
python -m judge.status p-list-orders-missing   # 跑公開測資
pytest problems/basic/p-list-orders-missing              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
