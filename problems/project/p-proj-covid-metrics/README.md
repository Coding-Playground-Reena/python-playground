# Covid 分析 1：每日指標

> 對應課程：Python 程式設計 · Assignment 02　｜　`p-proj-covid-metrics`

你是公共衛生資料分析師，要針對幾個重點國家算出每天的疫情指標。

**輸入**（程式在題目資料夾裡執行）：

- `config.json`：`paths.data_dir`／`paths.out_dir`、`time.start`／`time.end`（日期範圍，含頭尾）、`scope.countries`（國家清單）、`metrics.si_days`（代間隔，預設 4.8）、`metrics.lag_cfr`（致死率的滯後天數，預設 14）
- `<data_dir>/full_grouped.csv`：每個國家每天一列的**累計**數字，欄位 `Date`、`Country/Region`、`Confirmed`、`Deaths`…
- `<data_dir>/worldometer_data.csv`：欄位 `Country/Region`、`Population`…

**要做的事**（照順序，每個國家各算各的）：

1. 依 `scope.countries` 與日期範圍篩選，依國家、日期排序（**先篩選再算新增**）
2. `new_cases`、`new_deaths`：累計數的每日差（範圍第一天沒有前一天，是空白；差為**負數**〔資料回溯修正〕也視為空白）
3. `new_cases_ma7`、`new_deaths_ma7`：七日移動平均（`rolling(7, min_periods=1)`，空白不計入）
4. `Rt` ＝ `exp( (log(new_cases_ma7_t) − log(new_cases_ma7_{t−1})) × si_days )`；`new_cases_ma7` ≤ 0 時視為空白
5. `population`：用國名**完全相同**對 `worldometer_data.csv` 的 `Population`；找不到就是空白
6. `cases_per_million`、`deaths_per_million`：`new_*_ma7 ÷ population × 1,000,000`
7. `cfr_lag` ＝ `new_deaths_ma7 ÷ （往前 lag_cfr 天的 new_cases_ma7）`；分母是 0 視為空白
8. `weekday`：星期一是 0、星期日是 6

**輸出**：`country_daily_metrics.csv`（寫進 `out_dir`，要自己建立資料夾），欄位依序是 `location,date,weekday,new_cases,new_deaths,new_cases_ma7,new_deaths_ma7,Rt,cases_per_million,deaths_per_million,cfr_lag,population`，依 `location`、`date` 排序，`date` 寫成 `YYYY-MM-DD`，算不出來的格子留空白。數字允許極小的浮點誤差。

> 作業的圖表（Rt 時序圖、每百萬死亡圖）不在這題評分，可以自己做做看。

## 範例

## 題目附的檔案

- `config.json`
- `data/full_grouped.csv`
- `data/worldometer_data.csv`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-proj-covid-metrics   # 跑公開測資
pytest problems/project/p-proj-covid-metrics              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
