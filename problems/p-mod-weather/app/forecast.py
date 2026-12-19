def celsius_to_fahrenheit(celsius: float) -> float:
    # 攝氏轉華氏
    return round(celsius * (9 / 5) + 32, 1)


def generate_forecast(city: str, temperature_c: float) -> str:
    # 產生天氣預報訊息
    return f"Today's forecast for {city}: {temperature_c}°C"
