import json
import os

import numpy as np
import pandas as pd

with open("config.json", encoding="utf-8") as f:
    cfg = json.load(f)
data_dir, out_dir = cfg["paths"]["data_dir"], cfg["paths"]["out_dir"]
os.makedirs(out_dir, exist_ok=True)

start, end = cfg["time"]["start"], cfg["time"]["end"]
countries = cfg["scope"]["countries"]
si, lag = float(cfg["metrics"]["si_days"]), int(cfg["metrics"]["lag_cfr"])

df = pd.read_csv(os.path.join(data_dir, "full_grouped.csv")).rename(columns={"Country/Region": "location", "Date": "date"})
df["date"] = pd.to_datetime(df["date"])
df = df.groupby(["location", "date"], as_index=False)[["Confirmed", "Deaths"]].sum()
df = df[df["location"].isin(countries) & (df["date"] >= start) & (df["date"] <= end)].sort_values(["location", "date"]).reset_index(drop=True)

for col, new in [("Confirmed", "new_cases"), ("Deaths", "new_deaths")]:
    d = df.groupby("location")[col].diff()
    df[new] = d.where(d >= 0)
for new in ("new_cases", "new_deaths"):
    df[new + "_ma7"] = df.groupby("location")[new].transform(lambda s: s.rolling(7, min_periods=1).mean())

lg = np.log(df["new_cases_ma7"].where(df["new_cases_ma7"] > 0))
df["Rt"] = np.exp((lg - lg.groupby(df["location"]).shift(1)) * si)

world = pd.read_csv(os.path.join(data_dir, "worldometer_data.csv"))
pop = dict(zip(world["Country/Region"], pd.to_numeric(world["Population"], errors="coerce")))
df["population"] = df["location"].map(pop).astype(float)
df["cases_per_million"] = df["new_cases_ma7"] / df["population"] * 1e6
df["deaths_per_million"] = df["new_deaths_ma7"] / df["population"] * 1e6
lagged = df.groupby("location")["new_cases_ma7"].shift(lag)
df["cfr_lag"] = (df["new_deaths_ma7"] / lagged).replace([np.inf, -np.inf], np.nan)
df["weekday"] = df["date"].dt.dayofweek
df["date"] = df["date"].dt.strftime("%Y-%m-%d")
cols = ["location", "date", "weekday", "new_cases", "new_deaths", "new_cases_ma7", "new_deaths_ma7", "Rt", "cases_per_million", "deaths_per_million", "cfr_lag", "population"]
df[cols].to_csv(os.path.join(out_dir, "country_daily_metrics.csv"), index=False)
