# 咖啡訂單（變數）

> 對應課程：Python 程式設計 · Practice 1　｜　`p-vars-coffee-order`

請設計一個 Python 程式，宣告幾個變數來表示一筆咖啡訂單的資訊，並把訂單內容印出來。

訂單：客人 Alice、咖啡 Latte、數量 2、外帶 True。

## 範例

輸出：

```
== Order Detail ==
Customer Name: Alice
Coffee Type: Latte
Amount: 2
Take out? True
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 怎麼測

```bash
python -m judge.status p-vars-coffee-order   # 跑公開測資
pytest problems/basic/p-vars-coffee-order              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
