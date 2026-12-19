import math  # 引入 Python 內建數學模組


def circle_area(radius: float) -> float:
    """
    計算圓的面積
    """
    return round(math.pi * radius * radius, 2)
