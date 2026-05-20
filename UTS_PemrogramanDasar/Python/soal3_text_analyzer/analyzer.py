"""
analyzer.py — Modul utama analisis teks
"""

from utils import (
    hitung_baris,
    hitung_kata,
    hitung_vokal_konsonan,
    hitung_frekuensi,
    top_n_kata,
    grafik_ascii,
)

def analisis(path_input: str) -> dict:
    """
    Baca file teks dan lakukan analisis lengkap.
    Return dictionary berisi semua statistik.
    """
    try:
        with open(path_input, "r", encoding="utf-8") as f:
            teks = f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"File '{path_input}' tidak ditemukan.")
    except IOError as e:
        raise IOError(f"Gagal membaca file: {e}")

    freq       = hitung_frekuensi(teks)
    top        = top_n_kata(freq, n=5)
    vokal, kon = hitung_vokal_konsonan(teks)

    return {
        "jumlah_baris"       : hitung_baris(teks),
        "jumlah_kata"        : hitung_kata(teks),
        "jumlah_vokal"       : vokal,
        "jumlah_konsonan"    : kon,
        "frekuensi"          : freq,
        "top5"               : top,
        "grafik"             : grafik_ascii(top),
    }

def tulis_laporan(hasil: dict, path_output: str) -> None:
    """Tulis laporan statistik ke file report.txt."""
    baris = [
        "=" * 50,
        "       LAPORAN ANALISIS TEKS",
        "=" * 50,
        "",
        f"  Jumlah Baris   : {hasil['jumlah_baris']}",
        f"  Jumlah Kata    : {hasil['jumlah_kata']}",
        f"  Huruf Vokal    : {hasil['jumlah_vokal']}",
        f"  Huruf Konsonan : {hasil['jumlah_konsonan']}",
        "",
        "-" * 50,
        "  5 KATA PALING SERING MUNCUL",
        "-" * 50,
    ]
    for i, (kata, frek) in enumerate(hasil["top5"], 1):
        baris.append(f"  {i}. {kata:<20} ({frek} kali)")

    baris += [
        "",
        "-" * 50,
        "  GRAFIK FREKUENSI KATA",
        "-" * 50,
        hasil["grafik"],
        "",
        "=" * 50,
    ]

    with open(path_output, "w", encoding="utf-8") as f:
        f.write("\n".join(baris))
    print(f"  [OK] Laporan disimpan ke '{path_output}'")
