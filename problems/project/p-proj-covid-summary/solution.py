import json
import os

import numpy as np
import pandas as pd

with open("config.json", encoding="utf-8") as f:
    cfg = json.load(f)
data_dir, out_dir = cfg["paths"]["data_dir"], cfg["paths"]["out_dir"]
os.makedirs(out_dir, exist_ok=True)

daily = pd.read_csv(os.path.join(data_dir, "country_daily_metrics.csv"))
rows = []
for loc, g in daily.groupby("location"):
    rt = g["Rt"]
    peak_date = g.loc[rt.idxmax(), "date"] if rt.notna().any() else ""
    wk = g.loc[g["weekday"] < 5, "new_cases"].mean()
    we = g.loc[g["weekday"] >= 5, "new_cases"].mean()
    ratio = np.nan if (pd.isna(wk) or wk == 0) else we / wk
    cfr = g["cfr_lag"]
    rows.append({"location": loc, "rt_peak": rt.max(), "rt_peak_date": peak_date,
                 "deaths_per_million_p90": g["deaths_per_million"].quantile(0.50),
                 "cfr_lag_median": cfr.median(), "cfr_lag_iqr": cfr.quantile(0.75) - cfr.quantile(0.25),
                 "weekend_effect_ratio": ratio})
pd.DataFrame(rows).sort_values("location").to_csv(os.path.join(out_dir, "country_summary.csv"), index=False)
