# 日記系統（寫入、追加、插入）

> 對應課程：Python 程式設計 · Practice 75　｜　`p-file-diary`

做一個簡單的「日記系統」，依序：

1. 建立新日記檔 `diary.txt`，寫入 `Day 1: Today I learned Python file write mode.`（用**寫入模式**，檔案如果已經存在會被覆蓋）
2. 讀取並印出內容
3. **追加**一行 `Day 2: Today I practiced append mode.`
4. 在檔案**開頭**插入一行 `=== My Diary ===`，再讀取整份檔案並印出

最後的檔案內容與最後印出的內容：

```
=== My Diary ===
Day 1: Today I learned Python file write mode.
Day 2: Today I practiced append mode.
```

## 範例

輸出：

```
=== My Diary ===
Day 1: Today I learned Python file write mode.
Day 2: Today I practiced append mode.
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用 open() 讀寫檔案

## 怎麼測

```bash
python -m judge.status p-file-diary   # 跑公開測資
pytest problems/basic/p-file-diary              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
