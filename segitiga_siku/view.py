import subprocess

from segitiga_siku.core import hitung_keliling_segitiga_sku, hitung_luas_segitiga_sku


def tampilkan_submenu() -> None:
  while True:
    print("Kalkulator Segitiga Siku-Siku")
    print("-------------------------------")
    print("1. Hitung Keliling")
    print("2. Hitung Luas")
    print("0. Keluar")

    pilihan: int = int(input("Masukkan opsi: "))

    if pilihan == 0:
      subprocess.run("clear")
      break
    elif pilihan in (1, 2):
      alas: float = float(input("Masukkan nilai alas: "))
      tinggi: float = float(input("Masukkan nilai tinggi: "))

      match pilihan:
        case 1:
          print(
              "Keliling Segitiga Siku-Siku ="
              f" {hitung_keliling_segitiga_sku(alas, tinggi)}"
          )
        case 2:
          print(
              "Luas Segitiga Siku-Siku ="
              f" {hitung_luas_segitiga_sku(alas, tinggi)}"
          )
    else:
      print("Pilihan tidak sesuai. Silakan ulangi lagi.")