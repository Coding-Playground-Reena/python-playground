# 正整數判斷（三元運算子）

> 對應課程：Python 程式設計 · Practice 18　｜　`p-cond-positive-ternary`

下面這段程式用 `if / else` 判斷輸入的整數是不是正整數，請把它**改寫成三元運算子**（一行 `x if 條件 else y`）：

```python
num = int(input("Please input an integer: "))
if num > 0:
    print("Positive Integer")
else:
    print("Not Positive Integer")
```

輸出 `Positive Integer` 或 `Not Positive Integer`。

## 範例

輸入（每行一筆）：

```
5
```

輸出：

```
Positive Integer
```

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用三元運算子（不使用 if 區塊）

## 怎麼測

```bash
python -m judge.status p-cond-positive-ternary   # 跑公開測資
pytest problems/basic/p-cond-positive-ternary              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
