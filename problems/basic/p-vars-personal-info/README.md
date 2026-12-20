# 個人資訊（變數）

> 對應課程：Python 程式設計 · Practice 2　｜　`p-vars-personal-info`

請撰寫一個程式，設定以下個人資訊，並完整地輸出結果。請正確宣告所需的變數並使用適當的資料型別儲存資料：

- 姓名（字串）：Alice
- 年齡（整數）：21
- 身高（小數）：172.5
- 是否為學生（布林值）：True

## 範例

輸出：

```
Welcome to the personal information system. Please enter your personal information.
== Student Alice’s Report ==
Age: 21
Height: 172.5 cm
Student Identity: True
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 怎麼測

```bash
python -m judge.status p-vars-personal-info   # 跑公開測資
pytest problems/basic/p-vars-personal-info              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
