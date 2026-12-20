# Covid 分析 2：各國摘要

> 對應課程：Python 程式設計 · Assignment 02　｜　`p-proj-covid-summary`

把上一題的每日指標濃縮成各國摘要。這題的輸入是**已經算好**的 `country_daily_metrics.csv`（欄位同上一題的輸出），不用處理原始資料。

**輸入**：`config.json`（路徑設定）與 `<data_dir>/country_daily_metrics.csv`。

**輸出**：`country_summary.csv`（寫進 `out_dir`），每個國家一列、依 `location` 排序，欄位依序是：

| 欄位 | 意義 |
|---|---|
| `location` | 國家 |
| `rt_peak` | `Rt` 的最大值（空白不計） |
| `rt_peak_date` | 出現最大 `Rt` 的日期（`YYYY-MM-DD`）；`Rt` 全是空白就留空白 |
| `deaths_per_million_p90` | `deaths_per_million` 的第 90 百分位數（線性內插） |
| `cfr_lag_median` | `cfr_lag` 的中位數 |
| `cfr_lag_iqr` | `cfr_lag` 的第 75 百分位數減第 25 百分位數 |
| `weekend_effect_ratio` | 週末（`weekday` 5、6）的 `new_cases` 平均 ÷ 平日（0～4）的 `new_cases` 平均；平日平均是空白或 0 就留空白 |

各統計都**忽略空白值**；整欄都是空白時結果留空白。

## 範例

## 題目附的檔案

- `config.json`
- `data/country_daily_metrics.csv`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 怎麼測

```bash
python -m judge.status p-proj-covid-summary   # 跑公開測資
pytest problems/project/p-proj-covid-summary              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
