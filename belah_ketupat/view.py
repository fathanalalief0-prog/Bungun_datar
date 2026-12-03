import os

from belah_ketupat.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Belah Ketupat")
        print("------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls" if os.name == "nt" else "clear")
            break
        else:
            d1: float = float(input("Masukkan nilai diagonal 1: "))
            d2: float = float(input("Masukkan nilai diagonal 2: "))
            match pilihan:
                case 1:
                    print(f"Keliling Belah Ketupat = {hitung_keliling(d1, d2)}")
                case 2:
                    print(f"Luas Belah Ketupat = {hitung_luas(d1, d2)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")