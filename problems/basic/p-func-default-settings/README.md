# 預設設定字典

> 對應課程：Python 程式設計 · Practice 63　｜　`p-func-default-settings`

應用程式每次啟動都要產生一份預設設定檔。請撰寫一個函式：**不接收任何參數**，回傳預設的設定字典：

| 項目 | 值 |
|---|---|
| language | English |
| theme | Light |
| volume | 70 |

呼叫你的函式，把結果存成 `settings`，再用 `settings["language"]` 等印出：

```
English
Light
70
```

## 範例

輸出：

```
English
Light
70
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 def 定義函式
- 函式用 return 回傳結果
- 使用字典

## 怎麼測

```bash
python -m judge.status p-func-default-settings   # 跑公開測資
pytest problems/basic/p-func-default-settings              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
