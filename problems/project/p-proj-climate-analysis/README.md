# 氣候分析 4：城市與國家差異、高溫統計、相關係數

> 對應課程：Python 程式設計 · Assignment 01　｜　`p-proj-climate-analysis`

最後一步：用前面算好的年平均，做三份分析報表。這題的輸入是**已經算好的**年平均檔案，不用再處理原始資料。

**輸入**（都在 `data_dir`）：`global_yearly_temperature.csv`（`Year,GlobalMeanTemp`）、`country_yearly_<國家>.csv`（`Year,Country,CountryMeanTemp`，空白換成 `_`）、`city_yearly_temperature.csv`（`City,Country,Year,CityMeanTemp`）。
`config.json` 裡另有 `scope.countries`、`scope.cities`，以及 `reports.extreme_city.threshold`（高溫門檻）、`reports.correlation_matrix.include`（`Global`／`Countries`／`Cities` 的子集合）。

**輸出**（寫進 `out_dir`）：

1. `city_vs_country_diff.csv`：欄位 `City,Country,n_years_overlap,diff_slope_degC_per_year,mean_diff_degC,std_diff_degC`，依 `Country`、`City` 排序。每個城市（所在國家有年平均檔才算）：把城市與國家的年平均**依年份對齊**（只留兩邊都有的年份），差異＝城市 − 國家；`n_years_overlap` 是對齊的年數，`diff_slope_degC_per_year` 是差異對年份的線性擬合斜率，`mean_diff_degC` 是平均，`std_diff_degC` 是**樣本**標準差（`ddof=1`）
2. `city_extreme_heat_stats.csv`：欄位 `City,Country,count_years,count_over_threshold,ratio_over_threshold`，依 `Country`、`City` 排序。`count_over_threshold` 是「年平均**大於**門檻」的年數，比例＝它 ÷ `count_years`
3. `correlation_matrix.csv`：相關係數矩陣（`np.corrcoef`）。序列名稱：`Global`、`Country:<國家>`、`City:<城市>,<國家>`；順序是 Global → `scope.countries` 的順序 → `scope.cities` 的順序，只放 `include` 有列到的類別。只用**所有序列都有資料的共同年份**。第一列是標題列（第一格留空），第一欄是序列名稱

## 範例

## 題目附的檔案

- `config.json`
- `data/city_yearly_temperature.csv`
- `data/country_yearly_France.csv`
- `data/country_yearly_Germany.csv`
- `data/global_yearly_temperature.csv`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-proj-climate-analysis   # 跑公開測資
pytest problems/project/p-proj-climate-analysis              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
