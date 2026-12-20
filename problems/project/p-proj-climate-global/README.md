# 氣候分析 1：全球年平均與趨勢

> 對應課程：Python 程式設計 · Assignment 01　｜　`p-proj-climate-global`

你是資料分析師，要用歷史氣溫資料量化全球暖化趨勢。這是「歐洲氣候變遷資料分析」的第一步。

**輸入**（程式在題目資料夾裡執行）：

- `config.json`：`paths.data_dir`（資料資料夾）、`paths.out_dir`（輸出資料夾）、`time.year_start`／`time.year_end`（分析年份，含頭尾）
- `<data_dir>/GlobalTemperatures.csv`：每月一列，欄位 `dt`（日期）、`LandAndOceanAverageTemperature`（陸地加海洋月平均溫度，可能是空白）等

**要做的事**

1. 把 `dt` 轉成年份
2. 丟掉 `LandAndOceanAverageTemperature` 是空白的紀錄
3. 只留下年份在範圍內的資料
4. 每年算一個平均
5. 對「年份 → 年平均溫度」用 `np.polyfit(year, temp, deg=1)` 做線性擬合，取斜率（每年上升幾度）

**輸出**（寫進 `out_dir`，資料夾不存在要自己建立）：

- `global_yearly_temperature.csv`：欄位 `Year,GlobalMeanTemp`，依年份由小到大
- `global_yearly_temperature.csv.meta.json`：`{"slope_degC_per_year": <斜率>}`

數字比對允許極小的浮點誤差。資料資料夾與輸出資料夾的名稱**要從 `config.json` 讀**，評分時會換成別的名稱。

## 範例

## 題目附的檔案

- `config.json`
- `data/GlobalTemperatures.csv`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-proj-climate-global   # 跑公開測資
pytest problems/project/p-proj-climate-global              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
