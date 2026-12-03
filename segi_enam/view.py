import os

from segi_enam.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segi Enam")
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
                    print(f"Keliling Segi Enam = {hitung_keliling(sisi)}")
                case 2:
                    print(f"Luas Segi Enam = {hitung_luas(sisi)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")