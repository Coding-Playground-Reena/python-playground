# 作業完成登記系統

> 對應課程：Python 程式設計 · Practice 56　｜　`p-dict-homework`

老師登記學生作業是否完成，用字典 `{姓名: 是否完成}` 儲存，反覆顯示選單：

```
Please choose an operation:
1. Add student
2. Modify homework status
3. Delete student
4. Show all records
5. Exit
```

- `1`：輸入學生姓名，再輸入 `Has the homework been completed? (y/n)`（`y` → `True`，其他 → `False`）
- `2`：輸入要修改的姓名，再輸入 y/n，更新狀態
- `3`：輸入要刪除的姓名，印出 `Student Amy has been deleted.`
- `4`：直接印出整個字典，例如 `{'Amy': False}`
- `5`：印出 `System terminate.` 並結束

評分只檢查關鍵輸出行依序出現，選單與輸入提示怎麼印都可以。

## 範例

輸入（每行一筆）：

```
1
Amy
y
2
Amy
n
4
3
Amy
4
5
```

輸出：

```
{'Amy': False}
Student Amy has been deleted.
{}
System terminate.
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用字典
- 使用 while 迴圈

## 怎麼測

```bash
python -m judge.status p-dict-homework   # 跑公開測資
pytest problems/basic/p-dict-homework              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
