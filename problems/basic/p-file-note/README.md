# 記事本

> 對應課程：Python 程式設計 · Practice 75-1　｜　`p-file-note`

小明想做一個簡單的記事本程式：

1. 請使用者輸入一句記事，寫進 `notes.txt`，印出 `Your note has been saved.`
2. 印出 `--- Reading from file ---`，再把 `notes.txt` 的內容讀出來印在螢幕上

```
Please enter your note: Buy milk after work
Your note has been saved.
--- Reading from file ---
Buy milk after work
```

## 範例

輸入（每行一筆）：

```
Buy milk after work
```

輸出：

```
Your note has been saved.
--- Reading from file ---
Buy milk after work
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用 open() 讀寫檔案

## 怎麼測

```bash
python -m judge.status p-file-note   # 跑公開測資
pytest problems/basic/p-file-note              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
