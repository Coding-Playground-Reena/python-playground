# 兩組成績統計

> 對應課程：Python 程式設計 · Practice 41　｜　`p-list-score-stats`

有兩組學生成績：

```python
scores_A = [80, 75, 90, 85, 100]
scores_B = [70, 75, 90, 85, 100]
```

分別計算每組的總分、平均分、最高分、最低分，並比較兩組是否完全相同：

```
Group A - Total: 430, Average: 86.0, Max: 100, Min: 75
Group B - Total: 420, Average: 84.0, Max: 100, Min: 70
Are both groups exactly the same? False
```

## 範例

輸出：

```
Group A - Total: 430, Average: 86.0, Max: 100, Min: 75
Group B - Total: 420, Average: 84.0, Max: 100, Min: 70
Are both groups exactly the same? False
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 sum / max / min / len

## 怎麼測

```bash
python -m judge.status p-list-score-stats   # 跑公開測資
pytest problems/basic/p-list-score-stats              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
