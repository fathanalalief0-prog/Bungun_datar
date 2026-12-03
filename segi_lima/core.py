import math


def hitung_luas(s: float) -> float:
    return 0.25 * math.sqrt(5 * (5 + 2 * math.sqrt(5))) * pow(s, 2)


def hitung_keliling(s: float) -> float:
    return 5 * s