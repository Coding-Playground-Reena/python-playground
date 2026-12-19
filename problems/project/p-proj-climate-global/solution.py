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


df = pd.read_csv(os.path.join(data_dir, "GlobalTemperatures.csv"))
df["Year"] = pd.to_datetime(df["dt"]).dt.year
df = df.dropna(subset=["LandAndOceanAverageTemperature"])
df = df[(df["Year"] >= y0) & (df["Year"] <= y1)]
out = df.groupby("Year", as_index=False)["LandAndOceanAverageTemperature"].mean()
out = out.rename(columns={"LandAndOceanAverageTemperature": "GlobalMeanTemp"})
path = os.path.join(out_dir, "global_yearly_temperature.csv")
out.to_csv(path, index=False)
with open(path + ".meta.json", "w", encoding="utf-8") as f:
    json.dump({"slope_degC_per_year": slope(out["Year"], out["GlobalMeanTemp"])}, f)
