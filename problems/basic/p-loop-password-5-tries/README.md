# 密碼輸入（五次，遞增等待）

> 對應課程：Python 程式設計 · Practice 37　｜　`p-loop-password-5-tries`

使用者有 **5 次**輸入機會，正確密碼是 `admin`：

- 每次輸入錯誤，印出 `Wrong password, please wait X seconds...`（X 等於目前是第幾次錯誤：1、2、3…）
- 輸入正確：印出 `Access granted`
- 錯 5 次：印出 `Access denied`

> **不需要真的等待**（不要使用 `time.sleep`），只要印出訊息；否則會因為執行太久被判失敗。

## 範例

輸入（每行一筆）：

```
1234
abc
admin
```

輸出：

```
Wrong password, please wait 1 seconds...
Wrong password, please wait 2 seconds...
Access granted
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 怎麼測

```bash
python -m judge.status p-loop-password-5-tries   # 跑公開測資
pytest problems/basic/p-loop-password-5-tries              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
