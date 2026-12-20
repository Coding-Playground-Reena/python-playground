# 午餐訂餐統計（enumerate）

> 對應課程：Python 程式設計 · Practice 48 (follow-up)　｜　`p-list-orders-missing-enumerate`

同上一題，但請用 **`enumerate()`** 找出尚未填寫的學生位置並統計人數。輸出完全相同。

## 範例

輸出：

```
Missing responses at index: 1, 4
Ordered lunch: 3
Did not order lunch: 2
No response: 2
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 enumerate()

## 怎麼測

```bash
python -m judge.status p-list-orders-missing-enumerate   # 跑公開測資
pytest problems/basic/p-list-orders-missing-enumerate              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
