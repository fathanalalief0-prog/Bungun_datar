import os

from segi_lima.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segi Lima")
        print("--------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls" if os.name == "nt" else "clear")
            break
        else:
            sisi: float = float(input("Masukkan panjang sisi: "))
            match pilihan:
                case 1:
                    print(f"Keliling Segi Lima = {hitung_keliling(sisi)}")
                case 2:
                    print(f"Luas Segi Lima = {hitung_luas(sisi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")