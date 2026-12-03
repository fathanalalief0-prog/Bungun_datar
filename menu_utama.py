import os

import lingkaran.view
import persegi_panjang.view
import segitiga_siku.view
import persegi.view
import jajar_genjang.view
import segitiga_kaki.view
import segitiga_sisi.view
import trapesium.view
import belah_ketupat.view
import segi_lima.view
import segi_enam.view

def tampilkan_menu() -> None:
    while True:
        print("Kalkulator Bangun Datar")
        print("-----------------------")
        print("1. Persegi Panjang")
        print("2. Segitiga Siku-Siku")
        print("3. Lingkaran")
        print("4. Persegi")
        print("5. Jajar Genjang")
        print("6. Segitiga Sama Kaki")
        print("7. Segitiga Sama Sisi")
        print("8. Trapesium")
        print("9. Belah Ketupat")
        print("10. Segi Lima")
        print("11. Segi Enam")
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
            case 4:
                os.system("cls")
                persegi.view.tampilkan_submenu()
            case 5:
                os.system("cls")
                jajar_genjang.view.tampilkan_submenu()
            case 6:
                os.system("cls")
                segitiga_kaki.view.tampilkan_submenu()
            case 7:
                os.system("cls")
                segitiga_sisi.view.tampilkan_submenu()
            case 8:
                os.system("cls")
                trapesium.view.tampilkan_submenu()
            case 9:
                 os.system("cls")
                 belah_ketupat.view.tampilkan_submenu()
            case 10:
                 os.system("cls")
                 segi_lima.view.tampilkan_submenu()
            case 11:
                 os.system("cls")
                 segi_enam.view.tampilkan_submenu()
            case 0:
                os.system("cls")
                print("Terima kasih")
                break
            case _:
                print("Pilihan tidak valid")