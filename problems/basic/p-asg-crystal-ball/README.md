# 魔法水晶球（十年後）

> 對應課程：Python 程式設計 · Assignment 01（follow-up）　｜　`p-asg-crystal-ball`

同樣的水晶球，這次預言的是**十年後**：句子裡的年齡要寫成「輸入的年齡 + 10」。

依序輸入名字、年齡（整數）、最愛的事物，輸出：

`In a distant future, the adventurer named <名字>, at the age of <年齡+10>, will change the fate of the world through their love for <興趣>.`

## 範例

輸入（每行一筆）：

```
Alice
16
Programming
```

輸出：

```
In a distant future, the adventurer named Alice, at the age of 26, will change the fate of the world through their love for Programming.
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-asg-crystal-ball   # 跑公開測資
pytest problems/basic/p-asg-crystal-ball              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
