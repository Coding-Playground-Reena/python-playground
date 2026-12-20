# 平均分數

> 對應課程：Python 程式設計 · Practice 33　｜　`p-loop-average-score`

請撰寫一個程式，反覆讓使用者輸入學生分數（0~100）：

- 負數：顯示 `Invalid score. Skipped.`，跳過此次輸入
- 大於 100：顯示 `Score above 100 entered. Stopping input.`，結束輸入
- 其他有效分數：累加進總分並計算有效次數

最後輸出 `Average score: <平均>`（平均 = 總分 / 有效次數，保留兩位小數）。

## 範例

輸入（每行一筆）：

```
80
75
-5
90
105
```

輸出：

```
Invalid score. Skipped.
Score above 100 entered. Stopping input.
Average score: 81.67
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用 continue 與 break

## 怎麼測

```bash
python -m judge.status p-loop-average-score   # 跑公開測資
pytest problems/basic/p-loop-average-score              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
