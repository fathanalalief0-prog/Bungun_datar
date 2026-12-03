import os

import belah_ketupat.view
import lingkaran.view
import persegi_panjang.view
import segi_enam.view
import segi_lima.view
import segitiga_siku.view
import trapesium.view


def tampilkan_menu() -> None:
    while True:
        print("Kalkulator Bangun Datar")
        print("-----------------------")
        print("1. Persegi Panjang")
        print("2. Segitiga Siku-Siku")
        print("3. Lingkaran")
        print("4. Trapesium")
        print("5. Belah Ketupat")
        print("6. Segi Lima")
        print("7. Segi Enam")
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
                trapesium.view.tampilkan_submenu()
            case 5:
                os.system("cls")
                belah_ketupat.view.tampilkan_submenu()
            case 6:
                os.system("cls")
                segi_lima.view.tampilkan_submenu()
            case 7:
                os.system("cls")
                segi_enam.view.tampilkan_submenu()
            case 0:
                os.system("cls")
                print("Terima kasih")
                break
            case _:
                print("Pilihan tidak valid")


if __name__ == "__main__":
    tampilkan_menu()