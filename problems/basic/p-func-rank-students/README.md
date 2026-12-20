# 學生成績排名（lambda）

> 對應課程：Python 程式設計 · Practice 66–67　｜　`p-func-rank-students`

學生資料是 list，每位學生是 tuple `(name, score)`：

```python
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78), ("David", 92)]
```

實作 `rank_students(students)`：用 **lambda 搭配 `sorted()`**，依分數由高到低排序；分數相同時依名字的字母順序。函式回傳排序後的名單。

```
Ranked students: [('Bob', 92), ('David', 92), ('Alice', 85), ('Charlie', 78)]
```

## 範例

輸出：

```
Ranked students: [('Bob', 92), ('David', 92), ('Alice', 85), ('Charlie', 78)]
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 def 定義函式
- 使用 lambda 與 sorted()

## 怎麼測

```bash
python -m judge.status p-func-rank-students   # 跑公開測資
pytest problems/basic/p-func-rank-students              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
