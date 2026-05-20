"""
SOAL 3 — ANALISIS TEKS OTOMATIS (Python Advanced)
Konsep: file I/O, string, dictionary, modul, grafik ASCII

Cara jalankan:
  python3 main.py                          # default: input.txt -> report.txt
  python3 main.py --file input.txt         # tentukan file input
  python3 main.py --file artikel.txt --output laporan.txt
"""

import argparse
import sys
import os

# Tambahkan direktori ini ke path agar modul lokal bisa diimport
sys.path.insert(0, os.path.dirname(__file__))

from analyzer import analisis, tulis_laporan

def parse_args():
    parser = argparse.ArgumentParser(
        description="Analisis teks otomatis — UTS Pemrograman Dasar"
    )
    parser.add_argument(
        "--file", "-f",
        default=os.path.join(os.path.dirname(__file__), "input.txt"),
        help="Path file teks input (default: input.txt)"
    )
    parser.add_argument(
        "--output", "-o",
        default=os.path.join(os.path.dirname(__file__), "report.txt"),
        help="Path file laporan output (default: report.txt)"
    )
    return parser.parse_args()

def tampilkan_hasil(hasil: dict) -> None:
    """Cetak ringkasan hasil analisis ke layar."""
    print("\n" + "=" * 52)
    print("         LAPORAN ANALISIS TEKS")
    print("=" * 52)
    print(f"  Jumlah Baris   : {hasil['jumlah_baris']}")
    print(f"  Jumlah Kata    : {hasil['jumlah_kata']}")
    print(f"  Huruf Vokal    : {hasil['jumlah_vokal']}")
    print(f"  Huruf Konsonan : {hasil['jumlah_konsonan']}")
    print()
    print("  5 KATA PALING SERING MUNCUL:")
    print("  " + "-" * 48)
    for i, (kata, frek) in enumerate(hasil["top5"], 1):
        print(f"  {i}. {kata:<22} ({frek} kali)")
    print()
    print("  GRAFIK FREKUENSI KATA:")
    print("  " + "-" * 48)
    print(hasil["grafik"])
    print("=" * 52 + "\n")

def main():
    args = parse_args()

    print(f"\n  Menganalisis file: '{args.file}'...")

    try:
        hasil = analisis(args.file)
    except (FileNotFoundError, IOError) as e:
        print(f"  [ERROR] {e}")
        sys.exit(1)

    tampilkan_hasil(hasil)
    tulis_laporan(hasil, args.output)

if __name__ == "__main__":
    main()
