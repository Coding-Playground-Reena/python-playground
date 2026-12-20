# 行程速度與速限

> 對應課程：Python 程式設計 · Assignment 02　｜　`p-asg-trip-speed`

依序輸入三行：**行駛距離（公里）、花費時間（小時）、道路速限（公里／小時）**，都轉成小數。先輸出距離、時間與平均速度（距離 ÷ 時間），再用平均速度和速限做三個比較，輸出布林值：

```
Distance traveled: <距離> km
Time spent: <時間> hours
Average speed: <平均速度> km/h
Is average speed greater than speed limit? <True/False>
Is average speed equal to speed limit? <True/False>
Is average speed less than speed limit? <True/False>
```

## 範例

輸入（每行一筆）：

```
150.0
2.0
80.0
```

輸出：

```
Distance traveled: 150.0 km
Time spent: 2.0 hours
Average speed: 75.0 km/h
Is average speed greater than speed limit? False
Is average speed equal to speed limit? False
Is average speed less than speed limit? True
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-asg-trip-speed   # 跑公開測資
pytest problems/basic/p-asg-trip-speed              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
