# 餐廳訂位系統

> 對應課程：Python 程式設計 · Practice 52　｜　`p-tuple-reservations`

餐廳的訂位資料是一個 list，每筆是 tuple `(姓名, 人數, 時間)`：

| 顧客姓名 | 人數 | 訂位時間 |
|---|---|---|
| Alice | 2 | 18:30 |
| Bob | 4 | 19:00 |
| Charlie | 3 | 19:00 |
| Diana | 5 | 20:00 |

程式先印出選單，輸入選項（**只執行一次**）：

```
Welcome to the Reservation System
1. Show all reservations
2. Find the largest reservation
3. Show reservations at a specific time
4. Add a new reservation
Enter your choice (1-4): 
```

- `1`：印出 `All Reservations:`，接著每筆一行 `Alice - 2 people at 18:30`
- `2`：印出 `Largest reservation:`，接著人數最多那筆（格式同上）
- `3`：再輸入時間（例如 `19:00`），印出 `Reservations at 19:00:`，接著該時段每筆一行 `Bob - 4 people`
- `4`：再輸入一行 `David, 5, 20:30`，新增後印出 `Final Reservation List: [('Alice', 2, '18:30'), ..., ('David', 5, '20:30')]`（印出整個 list，每筆是 tuple，人數是整數）

## 範例

輸入（每行一筆）：

```
1
```

輸出：

```
All Reservations:
Alice - 2 people at 18:30
Bob - 4 people at 19:00
Charlie - 3 people at 19:00
Diana - 5 people at 20:00
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-tuple-reservations   # 跑公開測資
pytest problems/basic/p-tuple-reservations              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
