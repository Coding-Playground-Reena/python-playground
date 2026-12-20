# Tuple 成績資料

> 對應課程：Python 程式設計 · Practice 46　｜　`p-tuple-scores`

成績資料（tuple）：`score_tuple = (88, 95, 70, 100, 66, 45, 82)`。

1. 印出原始資料（維持 tuple，不能修改）
2. 用**切片**取出第 2 筆到第 4 筆（不含最後一筆）並印出
3. 轉成 list、由小到大排序後印出

```
Original scores (tuple): (88, 95, 70, 100, 66, 45, 82)
Sliced scores (index 1 to 4): (95, 70, 100)
Sorted scores (as list): [45, 66, 70, 82, 88, 95, 100]
```

## 範例

輸出：

```
Original scores (tuple): (88, 95, 70, 100, 66, 45, 82)
Sliced scores (index 1 to 4): (95, 70, 100)
Sorted scores (as list): [45, 66, 70, 82, 88, 95, 100]
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用切片與 list()

## 怎麼測

```bash
python -m judge.status p-tuple-scores   # 跑公開測資
pytest problems/basic/p-tuple-scores              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
