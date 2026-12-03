import os

from trapesium.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Trapesium")
        print("--------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls" if os.name == "nt" else "clear")
            break
        else:
            match pilihan:
                case 1:
                    a: float = float(input("Masukkan sisi a (sejajar atas): "))
                    b: float = float(input("Masukkan sisi b (sejajar bawah): "))
                    c: float = float(input("Masukkan sisi c (miring kiri): "))
                    d: float = float(input("Masukkan sisi d (miring kanan): "))
                    print(f"Keliling Trapesium = {hitung_keliling(a, b, c, d)}")
                case 2:
                    a: float = float(input("Masukkan sisi a (sejajar atas): "))
                    b: float = float(input("Masukkan sisi b (sejajar bawah): "))
                    t: float = float(input("Masukkan tinggi: "))
                    print(f"Luas Trapesium = {hitung_luas(a, b, t)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")