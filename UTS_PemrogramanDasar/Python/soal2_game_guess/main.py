"""
SOAL 2 — GAME "GUESS BATTLE"
Konsep: loop, conditional, modul, file handling, JSON
"""

import sys

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLOR = True
except ImportError:
    COLOR = False

from game import main_game
from scoreboard import save_score, tampilkan_top5

def c(color, text):
    if not COLOR:
        return text
    return color + text + Style.RESET_ALL

def banner():
    print(c(Fore.CYAN,   "\n  +========================================+"))
    print(c(Fore.CYAN,   "  |        GUESS BATTLE                    |"))
    print(c(Fore.WHITE,  "  |  Multi-Level Number Guessing Game      |"))
    print(c(Fore.YELLOW, "  |       UTS Pemrograman Dasar            |"))
    print(c(Fore.CYAN,   "  +========================================+\n"))

def login() -> str:
    """Minta nama pemain, validasi tidak kosong."""
    while True:
        try:
            nama = input(c(Fore.GREEN, "  Masukkan nama pemain: ")).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            sys.exit(0)
        if nama:
            return nama
        print(c(Fore.RED, "  Nama tidak boleh kosong!"))

def main():
    banner()

    while True:
        print(c(Fore.WHITE, "  +------------------+"))
        print(c(Fore.WHITE, "  |  MENU UTAMA      |"))
        print(c(Fore.WHITE, "  |  1. Main Game    |"))
        print(c(Fore.WHITE, "  |  2. Lihat Skor   |"))
        print(c(Fore.WHITE, "  |  0. Keluar       |"))
        print(c(Fore.WHITE, "  +------------------+"))

        try:
            pilihan = input(c(Fore.GREEN, "  Pilihan: ")).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if pilihan == "1":
            nama = login()
            hasil = main_game(nama)
            if hasil["skor_total"] > 0 or hasil["detail"]:
                save_score(hasil["nama"], hasil["skor_total"])
            tampilkan_top5()

        elif pilihan == "2":
            tampilkan_top5()

        elif pilihan == "0":
            print(c(Fore.CYAN, "\n  Sampai jumpa! Terima kasih sudah bermain. 👋\n"))
            break

        else:
            print(c(Fore.RED, "  Pilihan tidak valid!\n"))

if __name__ == "__main__":
    main()
