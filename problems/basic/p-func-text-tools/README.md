# 字串小工具（lambda 字典）

> 對應課程：Python 程式設計 · Practice 68　｜　`p-func-text-tools`

建立字典 `text_tools`，裡面放三個 **lambda** 小工具：

| 工具名稱 | 功能 | 範例 |
|---|---|---|
| `lower` | 轉成小寫 | `"HELLO"` → `"hello"` |
| `remove_spaces` | 去除**所有**空白（包含中間的） | `"a b c"` → `"abc"` |
| `truncate` | 字串長度超過 10 就截斷成前 10 個字元並加上 `...` | `"hellopythonrocks"` → `"hellopytho..."` |

```
Lowercase: hello python
No spaces: Python
Truncated: hellopytho...
```

## 範例

輸出：

```
Lowercase: hello python
No spaces: Python
Truncated: hellopytho...
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 lambda 與字典

## 怎麼測

```bash
python -m judge.status p-func-text-tools   # 跑公開測資
pytest problems/basic/p-func-text-tools              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
