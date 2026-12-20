# 型別轉換

> 對應課程：Python 程式設計 · Practice 5（型別轉換）　｜　`p-io-type-conversion`

請撰寫一個 Python 程式，讓使用者輸入一些資訊（全部以字串輸入，各一行），並在程式中轉換為對應的型別，再進行簡單的運算或輸出驗證。

- 年齡（字串，轉成 int）→ 印出明年幾歲
- 體溫（字串，轉成 float）
- 是否感冒（字串，直接印出）

## 範例

輸入（每行一筆）：

```
26
36.7
False
```

輸出：

```
== Data Type Conversion Result ==
Age next year: 27
Your body temperature: 36.7
Are you sick? False
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-io-type-conversion   # 跑公開測資
pytest problems/basic/p-io-type-conversion              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
