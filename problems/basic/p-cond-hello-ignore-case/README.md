# 字串比對：hello（不分大小寫）

> 對應課程：Python 程式設計 · Practice 14（follow-up）　｜　`p-cond-hello-ignore-case`

延續上一題，這次**不分大小寫**：只要輸入的單字是 `hello`（`Hello`、`HELLO` 都算），就輸出 `You said hello!`；否則輸出 `Wrong word.`。

## 範例

輸入（每行一筆）：

```
hello
```

輸出：

```
You said hello!
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-cond-hello-ignore-case   # 跑公開測資
pytest problems/basic/p-cond-hello-ignore-case              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
