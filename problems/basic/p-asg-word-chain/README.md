# 接龍問題

> 對應課程：Python 程式設計 · Assignment 07　｜　`p-asg-word-chain`

接龍遊戲：先輸入整數 N（1 ≤ N ≤ 10），接著輸入 N 個字串（只含英文字母、數字與底線），請把它們放進一個 **list**。

如果這串字串能**接成一圈**，就輸出 `Success!`，否則輸出 `Fail!`。接成一圈的意思是：

- 每個字串的**第一個字元**，等於前一個字串的**最後一個字元**
- 最後一個字串的**最後一個字元**，等於第一個字串的**第一個字元**（接回頭）

只有一個字串時，它自己的頭尾字元要相同才算成功。

## 範例

輸入（每行一筆）：

```
5
test
template
element
terrible
estimate
```

輸出：

```
Fail!
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 寫法要求

- 使用 list 存放資料

## 怎麼測

```bash
python -m judge.status p-asg-word-chain   # 跑公開測資
pytest problems/basic/p-asg-word-chain              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
