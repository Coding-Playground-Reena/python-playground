# 學生選課系統

> 對應課程：Python 程式設計 · Practice 60　｜　`p-dict-course-system`

課程列表是 list，每筆是 tuple `(課號, 課名)`：`CS101 Programming`、`MA101 Calculus`、`PH101 Physics`。
學生選課是字典：`Alice: [CS101, MA101]`、`Bob: [PH101]`、`Charlie: [CS101, PH101]`。

程式先印出選單，之後用 `while` 反覆輸入選項：

```
== Student Course Management System ==
1. Show all courses
2. Query a student's courses
3. Add a new student
4. Show students by course
5. Exit
```

- `1`：印出 `Course List:`，每門課一行 `CS101 - Programming`
- `2`：輸入學生姓名，印出 `Alice's courses:`，每門課一行（課號 - 課名）
- `3`：輸入新學生姓名，再輸入課號（逗號分隔，例如 `MA101, PH101`），存進字典（不用印訊息）
- `4`：輸入課號，印出 `Students enrolled in CS101 - Programming:`，每位學生一行 `- Alice`（依字典順序）
- `5`：印出 `Program Exit` 並結束

評分只檢查關鍵輸出行依序出現，選單與輸入提示怎麼印都可以。

## 範例

輸入（每行一筆）：

```
1
3
David
MA101, PH101
2
David
4
CS101
5
```

輸出：

```
Course List:
CS101 - Programming
MA101 - Calculus
PH101 - Physics
David's courses:
MA101 - Calculus
PH101 - Physics
Students enrolled in CS101 - Programming:
- Alice
- Charlie
Program Exit
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用字典
- 使用 while 迴圈

## 怎麼測

```bash
python -m judge.status p-dict-course-system   # 跑公開測資
pytest problems/basic/p-dict-course-system              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
