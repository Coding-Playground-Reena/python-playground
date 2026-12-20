# 簡易計算機（例外處理）

> 對應課程：Python 程式設計 · Practice 72　｜　`p-exc-calculator`

程式內有 `data = [10, 20, 30, 40, 50]`。依序輸入：

1. 索引值 `index`（整數）
2. 除數 `divisor`（可以是小數）

計算並印出 `Result: <data[index] / divisor>`，最後一定要印 `Program finished.`。

請用 **try-except** 保護程式，不能因為輸入錯誤而當掉，並依錯誤種類印出對應的訊息：

| 狀況 | 印出 |
|---|---|
| 輸入的不是數字 | `Invalid input. Please enter numbers only.` |
| 索引超出範圍 | `Index out of range.` |
| 除數是 0 | `Cannot divide by zero.` |

```
2        ← index
3        ← divisor
Result: 10.0
Program finished.
```

## 範例

輸入（每行一筆）：

```
2
3
```

輸出：

```
Result: 10.0
Program finished.
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用 try-except

## 怎麼測

```bash
python -m judge.status p-exc-calculator   # 跑公開測資
pytest problems/basic/p-exc-calculator              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
