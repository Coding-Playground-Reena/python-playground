# 分店滿意度

> 對應課程：Python 程式設計 · Practice 50　｜　`p-2d-branch-scores`

三間分店的顧客滿意度（二維 tuple，每筆 1～5 分）：

```python
scores = (
    (4, 3, 5, 2),  # Branch 1
    (5, 4, 4, 5),  # Branch 2
    (3, 2, 3, 4),  # Branch 3
)
```

1. 將 `scores` 轉成二維 list `score_list`
2. 計算每間分店的平均分數
3. 找出平均最高的分店

```
Branch 1 average score: 3.5
Branch 2 average score: 4.5
Branch 3 average score: 3.0
Best performing branch: Branch 2
```

## 範例

輸出：

```
Branch 1 average score: 3.5
Branch 2 average score: 4.5
Branch 3 average score: 3.0
Best performing branch: Branch 2
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用迴圈或生成式

## 怎麼測

```bash
python -m judge.status p-2d-branch-scores   # 跑公開測資
pytest problems/basic/p-2d-branch-scores              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
