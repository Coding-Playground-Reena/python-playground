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


glob = pd.read_csv(os.path.join(data_dir, "global_yearly_temperature.csv"))
city = pd.read_csv(os.path.join(data_dir, "city_yearly_temperature.csv"))
countries = {}
for name in cfg["scope"]["countries"]:
    p = os.path.join(data_dir, "country_yearly_" + name.replace(" ", "_") + ".csv")
    if os.path.exists(p):
        countries[name] = pd.read_csv(p)

rows = []
for (c, k), g in city.groupby(["City", "Country"]):
    if k not in countries:
        continue
    m = g.merge(countries[k], on="Year")
    diff = m["CityMeanTemp"].to_numpy() - m["CountryMeanTemp"].to_numpy()
    rows.append({"City": c, "Country": k, "n_years_overlap": len(m), "diff_slope_degC_per_year": slope(m["Year"], diff),
                 "mean_diff_degC": float(np.mean(diff)), "std_diff_degC": float(np.std(diff, ddof=0))})
pd.DataFrame(rows).sort_values(["Country", "City"]).to_csv(os.path.join(out_dir, "city_vs_country_diff.csv"), index=False)

thr = cfg["reports"]["extreme_city"]["threshold"]
rows = []
for (c, k), g in city.groupby(["City", "Country"]):
    over = int((g["CityMeanTemp"] > thr).sum())
    rows.append({"City": c, "Country": k, "count_years": len(g), "count_over_threshold": over, "ratio_over_threshold": over / len(g)})
pd.DataFrame(rows).sort_values(["Country", "City"]).to_csv(os.path.join(out_dir, "city_extreme_heat_stats.csv"), index=False)

include = cfg["reports"]["correlation_matrix"]["include"]
series = {}
if "Global" in include:
    series["Global"] = glob.set_index("Year")["GlobalMeanTemp"]
if "Countries" in include:
    for name, df in countries.items():
        series["Country:" + name] = df.set_index("Year")["CountryMeanTemp"]
if "Cities" in include:
    for c, k in cfg["scope"]["cities"]:
        g = city[(city["City"] == c) & (city["Country"] == k)]
        if not g.empty:
            series[f"City:{c},{k}"] = g.set_index("Year")["CityMeanTemp"]
common = sorted(set.intersection(*[set(s.index) for s in series.values()]))
mat = np.vstack([series[n].loc[common].to_numpy() for n in series])
pd.DataFrame(np.corrcoef(mat), index=list(series), columns=list(series)).to_csv(os.path.join(out_dir, "correlation_matrix.csv"))
