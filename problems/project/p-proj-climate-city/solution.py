import json
import os

import numpy as np
import pandas as pd

with open("config.json", encoding="utf-8") as f:
    cfg = json.load(f)
data_dir, out_dir = cfg["paths"]["data_dir"], cfg["paths"]["out_dir"]
y0, y1 = cfg["time"]["year_start"], cfg["time"]["year_end"]
os.makedirs(out_dir, exist_ok=True)


def slope(x, y):
    return float(np.polyfit(np.asarray(x, dtype=float), np.asarray(y, dtype=float), 1)[0])


frames = [pd.read_csv(os.path.join(data_dir, "GlobalLandTemperaturesByCity.csv"))]
if cfg["scope"].get("merge_city_tables", True):
    frames.append(pd.read_csv(os.path.join(data_dir, "GlobalLandTemperaturesByMajorCity.csv")))
df = pd.concat(frames, ignore_index=True)
df["Year"] = pd.to_datetime(df["dt"]).dt.year
df = df.dropna(subset=["AverageTemperature"])
df = df[(df["Year"] >= y0) & (df["Year"] <= y1)]
targets = {tuple(c) for c in cfg["scope"]["cities"]}
df = df[[(c, k) in targets for c, k in zip(df["City"], df["Country"])]]
out = df.groupby(["City", "Country", "Year"], as_index=False)["AverageTemperature"].mean()
out = out.rename(columns={"AverageTemperature": "CityMeanTemp"}).sort_values(["Country", "City", "Year"])
out.to_csv(os.path.join(out_dir, "city_yearly_temperature.csv"), index=False)
