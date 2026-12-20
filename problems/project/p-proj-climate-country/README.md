# 氣候分析 2：各國年平均

> 對應課程：Python 程式設計 · Assignment 01　｜　`p-proj-climate-country`

第二步：算出幾個國家各自的年平均氣溫。

**輸入**：`config.json`（同上，另有 `scope.countries`：國家名稱清單）與 `<data_dir>/GlobalLandTemperaturesByCountry.csv`（欄位 `dt`、`AverageTemperature`、`Country`，溫度可能空白）。

**要做的事**：轉年份、丟掉溫度空白的紀錄、只留年份範圍內的資料；對 `scope.countries` 裡的**每個國家**算年平均。資料裡找不到的國家就略過（不要當掉、不要輸出檔案）。

**輸出**：每個國家一個檔案 `country_yearly_<國家>.csv`（國家名稱裡的空白換成 `_`，例如 `country_yearly_United_Kingdom.csv`），欄位 `Year,Country,CountryMeanTemp`，依年份由小到大。

## 範例

## 題目附的檔案

- `config.json`
- `data/GlobalLandTemperaturesByCountry.csv`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-proj-climate-country   # 跑公開測資
pytest problems/project/p-proj-climate-country              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
