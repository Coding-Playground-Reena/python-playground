# 比賽報名

> 對應課程：Python 程式設計 · Assignment 04　｜　`p-asg-contest-register`

學校舉辦比賽，報名規則：

1. 只有**在校生**可以報名
2. 年級必須是 1～4，否則視為無效輸入
3. 大一、大二需要**老師推薦**；大三、大四不需要

依序輸入三行：是否為在校生（`True`／`False`，**不分大小寫**）、年級（整數）、是否有推薦（`True`／`False`）。依下列順序判斷並輸出一行：

- 不是在校生：`Register failed. You are not a student.`
- 年級無效：`Register failed. Invalid grade.`
- 大一大二沒有推薦：`Register failed. You need the recommendation.`
- 可以報名：`Register succeed.`

## 範例

輸入（每行一筆）：

```
False
3
True
```

輸出：

```
Register failed. You are not a student.
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-asg-contest-register   # 跑公開測資
pytest problems/basic/p-asg-contest-register              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
