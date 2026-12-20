# 數字三角形（遞減）

> 對應課程：Python 程式設計 · Practice 20-3　｜　`p-loop-triangle-countdown`

請撰寫一個程式，利用**迴圈**印出以下內容：

```
5
54
543
5432
54321
```

## 範例

輸出：

```
5
54
543
5432
54321
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用迴圈（不要直接把結果 print 出來）

## 怎麼測

```bash
python -m judge.status p-loop-triangle-countdown   # 跑公開測資
pytest problems/basic/p-loop-triangle-countdown              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
