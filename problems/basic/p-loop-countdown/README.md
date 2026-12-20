# 倒數計時

> 對應課程：Python 程式設計 · Practice 34　｜　`p-loop-countdown`

請使用 **for 迴圈**從 10 倒數到 1，最後印出 `Blast off!`：

```
10
9
8
...
1
Blast off!
```

## 範例

輸出：

```
10
9
8
7
6
5
4
3
2
1
Blast off!
```

> **輸出要完全一致**：這題連提示文字、標點、空格、換行都會逐字比對，請照範例輸出。

## 寫法要求

- 使用 for 迴圈

## 怎麼測

```bash
python -m judge.status p-loop-countdown   # 跑公開測資
pytest problems/basic/p-loop-countdown              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
