import math


def hitung_luas(d1: float, d2: float) -> float:
    return 0.5 * d1 * d2


def hitung_keliling(d1: float, d2: float) -> float:
    sisi: float = math.sqrt(pow(d1 / 2, 2) + pow(d2 / 2, 2))
    return 4 * sisi