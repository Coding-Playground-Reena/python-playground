# 咖啡訂單（輸入）

> 對應課程：Python 程式設計 · Practice 3　｜　`p-io-coffee-order`

請設計一個 Python 程式，宣告幾個變數來表示一筆咖啡訂單的資訊並讓使用者輸入這些資訊（依序：客人姓名、咖啡種類、數量、是否外帶，各一行），最後把訂單內容印出來。

## 範例

輸入（每行一筆）：

```
Alice
Latte
2
True
```

輸出：

```
== Order Detail ==
Customer Name: Alice
Coffee Type: Latte
Amount: 2
Take out? True
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 怎麼測

```bash
python -m judge.status p-io-coffee-order   # 跑公開測資
pytest problems/basic/p-io-coffee-order              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
