import os

from lingkaran.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Lingkaran")
        print("--------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls")
            break
        else:
            jari_jari: float = float( input("Masukkan nilai jari-jari: ") )
            match pilihan:
                case 1:
                    print(f"Keliling Lingkaran = {hitung_keliling(jari_jari)}")
                case 2:
                    print(f"Keliling Luas = {hitung_luas(jari_jari)}")
                case _:
                    print("Pilihan tidak sesuai. Silakan ulangi lagi.")