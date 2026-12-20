# 匯入模組：天氣預報

> 對應課程：Python 程式設計 · Practice 71　｜　`p-mod-weather`

專案結構如下（檔案都已經在資料夾裡）：

```
app/forecast.py     # celsius_to_fahrenheit()、generate_forecast()
config/settings.py  # DEFAULT_CITY、CELSIUS_TO_FAHRENHEIT、FAHRENHEIT_OFFSET
solution.py         # 你的 main.py
```

請在 `solution.py` 裡：

1. 從 `app/forecast.py` 匯入 `generate_forecast`、`celsius_to_fahrenheit`
2. 從 `config/settings.py` 匯入 `DEFAULT_CITY`、`CELSIUS_TO_FAHRENHEIT`、`FAHRENHEIT_OFFSET`
3. 設定 `temperature_c = 28`
4. 印出 `Today's forecast for Tokyo: 28°C / 82.4°F`（城市與數字都要由匯入的內容算出來）

## 範例

輸出：

```
Today's forecast for Tokyo: 28°C / 82.4°F
```

## 題目附的檔案

- `app/__init__.py`
- `app/forecast.py`
- `config/__init__.py`
- `config/settings.py`

（評分時這些檔案會是老師版本，改了不影響評分。）

> **提示文字**：`input()` 裡的提示想寫什麼、有沒有寫都可以，評分只看輸出的**最後幾行**。
> **結果輸出**：文字、標點、空格、大小寫要和範例一致（連英文冒號後的空格也算）。

## 寫法要求

- 使用 from … import

## 怎麼測

```bash
python -m judge.status p-mod-weather   # 跑公開測資
pytest problems/basic/p-mod-weather              # 或用 pytest
```

公開測資過了不代表完成——送出 PR 後還會用**隱藏測資**再驗一次，想想有沒有沒考慮到的輸入。
