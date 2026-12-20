# 書籍管理（字串格式化）

> 對應課程：Python 程式設計 · Practice 59　｜　`p-dict-books-format`

`books` 字典：key 是 ISBN，value 是 tuple `(書名, 作者, 出版日期, 價格)`：

| ISBN | 書名 | 作者 | 出版日期 | 價格 |
|---|---|---|---|---|
| 978-3-16-148410-0 | the great gatsby | f. scott fitzgerald | 1925-04-10 | 15.99 |
| 978-1-86197-876-9 | to kill a mockingbird | harper lee | 1960-07-11 | 10.99 |

書名與作者要**去除前後空白並格式化大小寫**。依序完成並印出（每本書印成四行）：

1. 顯示 `978-3-16-148410-0` 的資料
2. 把它的價格更新為 `17.99` 後再顯示一次
3. 新增 `978-0-452-28423-4`：`1984`、`George Orwell`、`1949-06-08`、`12.99`
4. 依新增順序顯示**所有**書籍

每本書的格式：

```
Book Title: The great gatsby
Author: F. scott fitzgerald
Publication Date: 1925-04-10
Price: 15.99
```

評分只檢查這些書籍區塊依序出現，你可以在區塊之間印標題文字。

## 範例

輸出：

```
Book Title: The great gatsby
Author: F. scott fitzgerald
Publication Date: 1925-04-10
Price: 15.99
Book Title: The great gatsby
Author: F. scott fitzgerald
Publication Date: 1925-04-10
Price: 17.99
Book Title: The great gatsby
Author: F. scott fitzgerald
Publication Date: 1925-04-10
Price: 17.99
Book Title: To kill a mockingbird
Author: Harper lee
Publication Date: 1960-07-11
Price: 10.99
Book Title: 1984
Author: George Orwell
Publication Date: 1949-06-08
Price: 12.99
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用字典
- 使用 strip() 與大小寫方法

## 怎麼測

```bash
python -m judge.status p-dict-books-format   # 跑公開測資
pytest problems/basic/p-dict-books-format              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
