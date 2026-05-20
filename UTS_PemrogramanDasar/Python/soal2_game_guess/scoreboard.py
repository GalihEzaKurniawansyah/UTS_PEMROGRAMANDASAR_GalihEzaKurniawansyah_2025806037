import json
import os

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLOR = True
except ImportError:
    COLOR = False

def c(color, text):
    if not COLOR:
        return text
    return color + text + Style.RESET_ALL

SCORES_FILE = os.path.join(os.path.dirname(__file__), "scores.json")

def load_scores() -> list:
    """Muat skor dari file JSON. Return list kosong jika file tidak ada."""
    if not os.path.exists(SCORES_FILE):
        return []
    try:
        with open(SCORES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, IOError):
        return []

def save_score(nama: str, skor: int) -> None:
    """
    Simpan skor pemain ke scores.json.
    Jika nama sudah ada, simpan skor tertinggi.
    """
    scores = load_scores()

    # Cari entry pemain yang sudah ada
    found = False
    for entry in scores:
        if entry.get("nama", "").lower() == nama.lower():
            if skor > entry.get("skor", 0):
                entry["skor"] = skor
            found = True
            break

    if not found:
        scores.append({"nama": nama, "skor": skor})

    # Urutkan descending berdasarkan skor
    scores.sort(key=lambda x: x.get("skor", 0), reverse=True)

    try:
        with open(SCORES_FILE, "w", encoding="utf-8") as f:
            json.dump(scores, f, indent=2, ensure_ascii=False)
        print(c(Fore.GREEN, f"  [OK] Skor {nama} ({skor} pts) berhasil disimpan."))
    except IOError as e:
        print(c(Fore.RED, f"  [ERROR] Gagal menyimpan skor: {e}"))

def tampilkan_top5() -> None:
    """Tampilkan 5 pemain dengan skor tertinggi."""
    scores = load_scores()

    print(c(Fore.YELLOW, "\n  +==============================+"))
    print(c(Fore.YELLOW, "  |      TOP 5 SCORE            |"))
    print(c(Fore.YELLOW, "  +==============================+"))

    if not scores:
        print(c(Fore.WHITE, "  (Belum ada skor tersimpan)"))
        return

    medals = ["🥇", "🥈", "🥉", "4.", "5."]
    for i, entry in enumerate(scores[:5]):
        nama  = entry.get("nama", "?")
        skor  = entry.get("skor", 0)
        medal = medals[i] if i < len(medals) else f"{i+1}."
        baris = f"  {medal}  {nama:<20} {skor:>5} pts"
        if i == 0:
            print(c(Fore.YELLOW, baris))
        elif i == 1:
            print(c(Fore.WHITE, baris))
        elif i == 2:
            print(c(Fore.MAGENTA, baris))
        else:
            print(c(Fore.CYAN, baris))

    print()
