# 遊樂園票價

> 對應課程：Python 程式設計 · Practice 19　｜　`p-cond-ticket-price`

你是遊樂園售票系統設計師，需要根據年齡與是否為學生決定門票價格：

- 年齡未滿 12 歲：兒童票 **50** 元（不論學生與否）
- 12 歲以上，是學生：學生票 **100** 元
- 12 歲以上，不是學生：全票 **200** 元

依序輸入（各一行）：年齡（整數）、是否為學生（`True` / `False`），最後輸出 `Ticket: <金額> dollar`。

## 範例

輸入（每行一筆）：

```
10
True
```

輸出：

```
Ticket: 50 dollar
```

> 評分只看輸出的**最後幾行**，所以 `input()` 裡的提示文字想寫什麼都可以。

## 怎麼測

```bash
python -m judge.status p-cond-ticket-price   # 跑公開測資
pytest problems/basic/p-cond-ticket-price              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
