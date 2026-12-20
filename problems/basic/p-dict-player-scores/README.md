# 玩家分數管理

> 對應課程：Python 程式設計 · Practice 58　｜　`p-dict-player-scores`

設計「玩家分數管理系統」，用 `while` 反覆顯示選單、輸入選項 1～5：

- `1`：輸入玩家名稱與分數（整數）。玩家已存在就**修改分數**，否則新增
- `2`：輸入玩家名稱。存在就刪除並印出 `Bob has been removed. Score was: 950`；不存在印出 `Player not found. Cannot remove.`
- `3`：刪除**最後一筆**玩家資料（成功時不用印任何訊息）；字典是空的就印出 `No data in dictionary.`
- `4`：印出 `All player records: {'Amy': 1350, 'Bob': 950}`（`All player records:` 後面接整個字典）
- `5`：印出 `Exiting program. Goodbye.` 並結束

評分只檢查關鍵輸出行依序出現，選單與輸入提示怎麼印都可以。

## 範例

輸入（每行一筆）：

```
1
Amy
1200
1
Bob
950
1
Amy
1350
4
2
Bob
2
Tom
3
3
5
```

輸出：

```
All player records: {'Amy': 1350, 'Bob': 950}
Bob has been removed. Score was: 950
Player not found. Cannot remove.
No data in dictionary.
Exiting program. Goodbye.
```

> **提示文字**：`input()` 的提示、選單等其他輸出想寫什麼都可以，評分只檢查範例中的那幾行有依序出現。
> **結果輸出**：那幾行的文字、標點、空格、大小寫要和範例一致。

## 寫法要求

- 使用字典
- 使用 while 迴圈

## 怎麼測

```bash
python -m judge.status p-dict-player-scores   # 跑公開測資
pytest problems/basic/p-dict-player-scores              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
