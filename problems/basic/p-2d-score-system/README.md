# 學生成績系統

> 對應課程：Python 程式設計 · Practice 54　｜　`p-2d-score-system`

學生成績存成 list，每位學生是 tuple `(name, score)`：Alice 85、Bob 58、Charlie 72、Diana 91。

程式先印出選單，之後用 `while` 迴圈反覆輸入選項：

```
Welcome to the Student Score System!
1. Show all students and scores
2. Show the top student
3. Show passing students (>= 60)
4. Add a new student
5. Exit
```

- `1`：印出 `All students:`，依**姓名排序**每人一行 `Alice - 85`
- `2`：印出 `Top student: Diana with 91 points.`
- `3`：印出 `Passing students:`，接著及格（≥ 60）的學生，每人一行 `Alice - 85`
- `4`：再輸入一行 `Ethan 63`（姓名與分數用空白隔開），印出 `Ethan - 63 has been added.`
- `5`：印出 `Program Exit.` 並結束

評分只檢查上面這些關鍵行**依序出現**，選單與輸入提示怎麼印都可以。

## 範例

輸入（每行一筆）：

```
4
Ethan 63
1
2
3
5
```

輸出：

```
Ethan - 63 has been added.
All students:
Alice - 85
Bob - 58
Charlie - 72
Diana - 91
Ethan - 63
Top student: Diana with 91 points.
Passing students:
Alice - 85
Charlie - 72
Diana - 91
Ethan - 63
Program Exit.
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用 while 迴圈

## 怎麼測

```bash
python -m judge.status p-2d-score-system   # 跑公開測資
pytest problems/basic/p-2d-score-system              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
