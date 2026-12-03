import os

from jajar_genjang.core import hitung_keliling, hitung_luas

def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Jajar Genjang")
        print("------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")
        
        pilihan: int = int(input("Masukkan Opsi: "))
        
        if pilihan == 0:
            os.system("cls")
            break
        else:
            match pilihan:
                case 1:
                    alas: float = float(input("Masukkan nilai alas: "))
                    sisi_miring: float = float(input("Masukkan nilai sisi miring: "))
                    print(f"Keliling jajar genjang= {hitung_keliling(alas, sisi_miring)}")
                case 2:
                    alas: float = float(input("Masukkan nilai alas: "))
                    tinggi: float = float(input("Masukkan nilai tinggi: "))
                    print(f"Luas jajar genjang= {hitung_luas(alas, tinggi)}")
                case _:
                    ("Pilihan tidak sesuai, Silahkan ulangi lagi")