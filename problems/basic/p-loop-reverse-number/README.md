# 反轉數字

> 對應課程：Python 程式設計 · Practice 24　｜　`p-loop-reverse-number`

請用一個 **while 迴圈**，輸入一個正整數，然後印出它的反轉數字。

例如 `12345` → `54321`。請用取餘數與整除的方式處理，不要把數字轉成字串再反轉。

## 範例

輸入（每行一筆）：

```
12345
```

輸出：

```
54321
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 寫法要求

- 使用 while 迴圈
- 不使用字串切片反轉

## 怎麼測

```bash
python -m judge.status p-loop-reverse-number   # 跑公開測資
pytest problems/basic/p-loop-reverse-number              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
