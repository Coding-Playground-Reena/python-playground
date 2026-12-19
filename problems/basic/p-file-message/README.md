# 留言檔

> 對應課程：Python 程式設計 · Practice 74　｜　`p-file-message`

寫一個程式：

1. 請使用者輸入一句留言，寫進 `message.txt`
2. 印出 `Your message has been saved.`
3. 印出 `--- Reading from file ---`，然後打開 `message.txt`，把讀到的內容印出來

```
Please enter your message: Hello Python!
Your message has been saved.
--- Reading from file ---
Hello Python!
```

## 範例

輸入（每行一筆）：

```
Hello Python!
```

輸出：

```
Your message has been saved.
--- Reading from file ---
Hello Python!
```

## 寫法要求

- 使用 open() 讀寫檔案

## 怎麼測

```bash
python -m judge.status p-file-message   # 跑公開測資
pytest problems/basic/p-file-message              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
