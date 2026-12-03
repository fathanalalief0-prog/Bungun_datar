import os

from persegi.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Persegi")
        print("------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")
        
        pilihan: int = int(input("Masukkan Opsi: "))
        
        if pilihan == 0:
            os.system("cls")
            break
        else:
            sisi: float = float(input("Masukkan Nilai Sisi: "))
            match pilihan:
                case 1:
                    print(f"Keliling Persegi= {hitung_keliling(sisi)}")
                case 2:
                    print(f"Luas Persegi= {hitung_luas(sisi)}")
                case _:
                    print("Pilihan tidak sesuai. Silahkan ulangi lagi")