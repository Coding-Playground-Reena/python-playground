# 累加（跳過負數）

> 對應課程：Python 程式設計 · Practice 31　｜　`p-loop-sum-skip-negative`

設計一個程式，讓使用者反覆輸入整數，每輸入一個就加進總和中：

- 輸入負數：顯示 `Negative numbers are not allowed. Try again.`，**不加總、也不結束**程式
- 輸入 `0`：顯示 `Total sum is: <總和>` 並結束程式

## 範例

輸入（每行一筆）：

```
10
5
-3
8
0
```

輸出：

```
Negative numbers are not allowed. Try again.
Total sum is: 23
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用 continue

## 怎麼測

```bash
python -m judge.status p-loop-sum-skip-negative   # 跑公開測資
pytest problems/basic/p-loop-sum-skip-negative              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
