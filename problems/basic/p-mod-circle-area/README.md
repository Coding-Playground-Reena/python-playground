# 匯入模組：圓面積

> 對應課程：Python 程式設計 · Practice 70　｜　`p-mod-circle-area`

資料夾裡已經有 `area.py`（內容見下）。請在 `solution.py`（等於 main.py）裡：

1. 從 `area.py` **匯入整個模組**
2. 呼叫 `circle_area()`，半徑設定為 `r = 5`
3. 印出 `The area of the circle is 78.54`

```python
# area.py
import math

def circle_area(radius: float) -> float:
    return round(math.pi * radius * radius, 2)
```

數字要由 `circle_area()` 算出來，不是自己寫死。

## 範例

輸出：

```
The area of the circle is 78.54
```

## 題目附的檔案

- `area.py`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用 import 匯入模組

## 怎麼測

```bash
python -m judge.status p-mod-circle-area   # 跑公開測資
pytest problems/basic/p-mod-circle-area              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
