# 漢堡店問卷調查（函式版）

> 對應課程：Python 程式設計 · Assignment 09（follow-up）　｜　`p-asg-burger-poll-func`

題目與「漢堡店問卷調查」完全相同（輸入格式、`Burger:` 與 `Popular:` 的輸出都一樣）。

差別是寫法：**每個功能都要寫成函式**，例如讀取問卷、整理票數、印出所有漢堡、印出最受歡迎的漢堡，最後由主程式依序呼叫。

輸入：每行 `姓名 漢堡名稱`，直到 `end`。
輸出：`Burger:`＋排序後的漢堡 list；`Popular:`＋票數最多的漢堡（名稱與人數一行、排序後的姓名 list 一行），平手時依漢堡名稱排序。

## 範例

輸入（每行一筆）：

```
Gabi Bacon
Falco Bacon
Colt Bacon
end
```

輸出：

```
Burger:
['Bacon']
Popular:
Bacon 3
['Colt', 'Falco', 'Gabi']
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 每個功能寫成函式

## 怎麼測

```bash
python -m judge.status p-asg-burger-poll-func   # 跑公開測資
pytest problems/basic/p-asg-burger-poll-func              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
