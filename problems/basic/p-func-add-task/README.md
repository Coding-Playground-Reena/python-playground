# 待辦清單：add_task

> 對應課程：Python 程式設計 · Practice 61　｜　`p-func-add-task`

撰寫函式 `add_task(tasks, task)`，把新任務加到待辦清單**最後面**。這個函式**不回傳任何值**，只負責更新清單內容。

```
Current to-do list: ['Finish homework', 'Buy milk', 'Go jogging']
```

## 範例

輸出：

```
Current to-do list: ['Finish homework', 'Buy milk', 'Go jogging']
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 def 定義函式

## 怎麼測

```bash
python -m judge.status p-func-add-task   # 跑公開測資
pytest problems/basic/p-func-add-task              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
