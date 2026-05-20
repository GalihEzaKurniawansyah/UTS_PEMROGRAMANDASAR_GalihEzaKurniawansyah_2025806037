"""
utils.py — Fungsi-fungsi bantu untuk Soal 3 (Analisis Teks)
"""

import re

VOKAL = set("aiueoAIUEO")

def bersihkan_kata(kata: str) -> str:
    """Hapus tanda baca dan ubah ke huruf kecil."""
    return re.sub(r"[^a-zA-Z]", "", kata).lower()

def hitung_baris(teks: str) -> int:
    """Hitung jumlah baris (termasuk baris kosong)."""
    return len(teks.splitlines())

def hitung_kata(teks: str) -> int:
    """Hitung jumlah kata (token yang dipisahkan spasi)."""
    return len(teks.split())

def hitung_vokal_konsonan(teks: str) -> tuple[int, int]:
    """Return (jumlah_vokal, jumlah_konsonan) dari seluruh teks."""
    vokal = sum(1 for ch in teks if ch in VOKAL)
    konsonan = sum(1 for ch in teks if ch.isalpha() and ch not in VOKAL)
    return vokal, konsonan

def hitung_frekuensi(teks: str) -> dict[str, int]:
    """
    Hitung frekuensi tiap kata.
    Abaikan kata dengan panjang < 3 karakter (kata penghubung pendek).
    """
    freq: dict[str, int] = {}
    for token in teks.split():
        kata = bersihkan_kata(token)
        if len(kata) >= 3:
            freq[kata] = freq.get(kata, 0) + 1
    return freq

def top_n_kata(freq: dict[str, int], n: int = 5) -> list[tuple[str, int]]:
    """Return n kata dengan frekuensi tertinggi, urut descending."""
    return sorted(freq.items(), key=lambda x: x[1], reverse=True)[:n]

def grafik_ascii(top_kata: list[tuple[str, int]], lebar: int = 30) -> str:
    """
    Buat grafik batang ASCII.
    Contoh:
      python  #########  (9)
    """
    if not top_kata:
        return ""
    maks = max(v for _, v in top_kata)
    baris = []
    for kata, frek in top_kata:
        batang_len = int((frek / maks) * lebar) if maks > 0 else 0
        batang = "#" * batang_len
        baris.append(f"  {kata:<20} {batang:<{lebar}}  ({frek})")
    return "\n".join(baris)
