# 十次輸入的偶數總和

> 對應課程：Python 程式設計 · Practice 32　｜　`p-loop-even-sum-10-inputs`

請撰寫一個程式，讓使用者輸入 **10 次**整數：

- 若是奇數：顯示 `Odd number skipped.`，不加進總和
- 完成 10 次輸入後，印出所有偶數的總和：`Total of even numbers: <總和>`

（負數與 0 也要正確判斷奇偶）

## 範例

輸入（每行一筆）：

```
4
7
10
-5
0
13
8
3
6
9
```

輸出：

```
Odd number skipped.
Odd number skipped.
Odd number skipped.
Odd number skipped.
Odd number skipped.
Total of even numbers: 28
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用 for 迴圈

## 怎麼測

```bash
python -m judge.status p-loop-even-sum-10-inputs   # 跑公開測資
pytest problems/basic/p-loop-even-sum-10-inputs              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
