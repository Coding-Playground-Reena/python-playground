# 輸入成績並統計

> 對應課程：Python 程式設計 · Practice 43　｜　`p-list-score-input`

輸入多筆學生成績（整數，以逗號分隔），例如 `85, 70, 90, 40, 100`。程式要：

1. 轉成整數 list 並印出
2. 逐一印出每個成績
3. 印出總分與平均分
4. 統計及格（≥ 60）與不及格人數

```
Scores entered: [85, 70, 90, 40, 100]
Score: 85
Score: 70
Score: 90
Score: 40
Score: 100
Total: 385
Average: 77.0
Pass count: 4
Fail count: 1
```

## 範例

輸入（每行一筆）：

```
85, 70, 90, 40, 100
```

輸出：

```
Scores entered: [85, 70, 90, 40, 100]
Score: 85
Score: 70
Score: 90
Score: 40
Score: 100
Total: 385
Average: 77.0
Pass count: 4
Fail count: 1
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-list-score-input   # 跑公開測資
pytest problems/basic/p-list-score-input              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
