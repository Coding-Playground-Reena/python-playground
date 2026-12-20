# 氣候分析 3：城市年平均（合併兩個檔案）

> 對應課程：Python 程式設計 · Assignment 01　｜　`p-proj-climate-city`

第三步：算出指定城市的年平均氣溫。城市資料分在兩個檔案：`GlobalLandTemperaturesByCity.csv` 與 `GlobalLandTemperaturesByMajorCity.csv`（欄位相同：`dt`、`AverageTemperature`、`City`、`Country`…；有些大城市兩邊都有，資料一樣）。

**輸入**：`config.json`（除了路徑與年份，還有 `scope.cities`：`[[城市, 國家], ...]`，和 `scope.merge_city_tables`：`true` 就把兩個檔案**合併**，`false` 只用 `GlobalLandTemperaturesByCity.csv`）。

**要做的事**：（合併）→ 轉年份、丟掉溫度空白的紀錄、年份範圍過濾 → 只留 `scope.cities` 指定的（城市, 國家）組合 → 每個城市每年算平均。

**輸出**：`city_yearly_temperature.csv`，欄位 `City,Country,Year,CityMeanTemp`，依 `Country`、`City`、`Year` 由小到大排序。

> 同名城市可能在不同國家，所以城市要連同國家一起比對。

## 範例

## 題目附的檔案

- `config.json`
- `data/GlobalLandTemperaturesByCity.csv`
- `data/GlobalLandTemperaturesByMajorCity.csv`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-proj-climate-city   # 跑公開測資
pytest problems/project/p-proj-climate-city              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
