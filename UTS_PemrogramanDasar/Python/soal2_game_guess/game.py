import random

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLOR = True
except ImportError:
    COLOR = False

def c(color, text):
    """Wrap text with colorama color if available."""
    if not COLOR:
        return text
    return color + text + Style.RESET_ALL

# Level configuration: (range_max, max_tries, label)
LEVELS = {
    1: (10,  3, "MUDAH  | Tebak 1-10  | 3 percobaan"),
    2: (50,  5, "SEDANG | Tebak 1-50  | 5 percobaan"),
    3: (100, 7, "SUSAH  | Tebak 1-100 | 7 percobaan"),
}

def hitung_skor(level: int, sisa_percobaan: int) -> int:
    """Skor = level * 50 + sisa_percobaan * 10"""
    return level * 50 + sisa_percobaan * 10

def main_game(nama: str) -> dict:
    """
    Jalankan satu sesi game untuk satu pemain.
    Return: {'nama': str, 'skor_total': int, 'detail': list}
    """
    skor_total = 0
    detail = []

    print(c(Fore.CYAN, f"\n  Halo, {nama}! Selamat datang di GUESS BATTLE 🎮"))
    print(c(Fore.YELLOW, "  Ada 3 level yang harus kamu taklukkan!\n"))

    for level, (range_max, max_tries, label) in LEVELS.items():
        print(c(Fore.MAGENTA, f"\n  +-------------------------------------+"))
        print(c(Fore.MAGENTA, f"  |  LEVEL {level}: {label}  |"))
        print(c(Fore.MAGENTA, f"  +-------------------------------------+"))

        angka_rahasia = random.randint(1, range_max)
        menang = False

        for percobaan in range(1, max_tries + 1):
            sisa = max_tries - percobaan
            print(c(Fore.WHITE, f"\n  Percobaan {percobaan}/{max_tries} "
                                f"(sisa: {sisa})"))
            try:
                tebakan = int(input(c(Fore.GREEN, f"  Tebak angka (1-{range_max}): ")))
            except ValueError:
                print(c(Fore.RED, "  ✗ Input harus berupa angka!"))
                continue
            except (EOFError, KeyboardInterrupt):
                print(c(Fore.RED, "\n  Game dihentikan."))
                return {"nama": nama, "skor_total": 0, "detail": []}

            if tebakan < 1 or tebakan > range_max:
                print(c(Fore.RED, f"  ✗ Angka harus antara 1 dan {range_max}!"))
                continue

            if tebakan == angka_rahasia:
                skor = hitung_skor(level, max_tries - percobaan)
                skor_total += skor
                print(c(Fore.GREEN, f"\n  ✔ BENAR! Angkanya adalah {angka_rahasia}!"))
                print(c(Fore.YELLOW, f"  🏆 Skor level ini: +{skor} poin"))
                detail.append({"level": level, "menang": True, "skor": skor})
                menang = True
                break
            elif tebakan < angka_rahasia:
                print(c(Fore.BLUE, "  ↑ Terlalu KECIL, coba lebih tinggi!"))
            else:
                print(c(Fore.RED, "  ↓ Terlalu BESAR, coba lebih rendah!"))

        if not menang:
            print(c(Fore.RED, f"\n  ✗ Kehabisan percobaan! "
                              f"Angkanya adalah {angka_rahasia}."))
            print(c(Fore.RED, "  Skor level ini: 0 poin"))
            detail.append({"level": level, "menang": False, "skor": 0})

    print(c(Fore.CYAN, f"\n  =================================="))
    print(c(Fore.YELLOW, f"  Total Skor {nama}: {skor_total} poin"))
    print(c(Fore.CYAN, f"  ==================================\n"))

    return {"nama": nama, "skor_total": skor_total, "detail": detail}
