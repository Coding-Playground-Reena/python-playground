# TODO: 讀 config.json，依設定讀資料、計算，並把報表寫進設定的輸出資料夾
import json

with open("config.json", encoding="utf-8") as f:
    cfg = json.load(f)
