import os

import lingkaran.view
import persegi_panjang.view
import segitiga_siku.view

def tampilkan_menu() -> None:
    while True:
        print("Kalkulator Bangun Datar")
        print("-----------------------")
        print("1. Persegi Panjang")
        print("2. Segitiga Siku-Siku")
        print("3. Lingkaran")
        print("0. Keluar")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                os.system("cls")
                persegi_panjang.view.tampilkan_submenu()
            case 2:
                os.system("cls")
                segitiga_siku.view.tampilkan_submenu()
            case 3:
                os.system("cls")
                lingkaran.view.tampilkan_submenu()
            case 0:
                os.system("cls")
                print("Terima kasih")
                break
            case _:
                print("Pilihan tidak valid")