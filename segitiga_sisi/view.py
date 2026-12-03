import os

from segitiga_sisi.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Sama Sisi")
        print("-----------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")
        
        pilihan:int = int(input("Masukkan opsi: "))
        
        if pilihan == 0:
            os.system("cls")
            break
        else:
            sisi:float = float(input("Masukkan nilai sisi: "))
            match pilihan:
                case 1:
                    print(f"Keliling segitiga sama sisi= {hitung_keliling(sisi)}")
                case 2:
                    print(f"Luas segitiga sama sisi= {hitung_luas(sisi)}")
                case _:
                    print("Pilihan tidak sesuai. Silahkan ulangi kembali.")