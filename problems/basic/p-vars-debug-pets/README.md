# Debug：寵物數量報告

> 對應課程：Python 程式設計 · Practice 1-1　｜　`p-vars-debug-pets`

下面這支程式有好幾個錯誤，請修好它，讓它印出：

- 貓 2 隻、鳥 5 隻（數字，不是字串）
- 有養狗（布林值 True）

提示：`+` 只能接字串；`,` 可以一次印出多個不同型別的項目。

## 範例

輸出：

```
I have 2 cats.
I have 5 birds.
Do I have a dog? True
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 怎麼測

```bash
python -m judge.status p-vars-debug-pets   # 跑公開測資
pytest problems/basic/p-vars-debug-pets              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
