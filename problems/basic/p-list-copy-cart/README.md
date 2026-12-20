# 備份購物車

> 對應課程：Python 程式設計 · Practice 47　｜　`p-list-copy-cart`

下面的程式要讓使用者能「取消操作並還原」：請在註解處**備份** `cart`（建立 `original_cart`），讓後面對 `cart` 的修改不影響 `original_cart`。

提示：`list2 = list1` 只是讓兩個名字指向同一份 list，**不是**複製。

```
Original cart: ['apple', 'banana', 'cherry']
Updated cart: ['apple', 'cherry', 'donut']
```

## 範例

輸出：

```
Original cart: ['apple', 'banana', 'cherry']
Updated cart: ['apple', 'cherry', 'donut']
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 怎麼測

```bash
python -m judge.status p-list-copy-cart   # 跑公開測資
pytest problems/basic/p-list-copy-cart              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
