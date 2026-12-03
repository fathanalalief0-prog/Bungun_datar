import os

from segitiga_kaki.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Sama Kaki")
        print("-----------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")
        
        pilihan:float = float(input("Masukkan Opsi: "))
        
        if pilihan == 0:
            os.system("cls")
            break
        else:
            match pilihan:
                case 1:
                    alas:float = float(input("Masukkan nilai alas: "))
                    sisi_kaki:float = float(input("Masukkan nilai sisi kaki: "))
                    print(f"Keliling segitiga sama kaki= {hitung_keliling(alas, sisi_kaki)}")
                case 2:
                    alas:float = float(input("Masukkan nilai alas: "))
                    tinggi:float = float(input("Masukkan nilai tinggi: "))
                    print(f"Luas segitiga sama kaki= {hitung_luas(alas, tinggi)}")
                case _:
                    print("Pilihan tidak sesuai. Silahkan ulangi lagi")