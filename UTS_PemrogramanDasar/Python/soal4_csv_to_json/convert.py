"""
SOAL 4 — KONVERSI DATA ANTAR FORMAT (Python bagian)
Konsep: integrasi lintas bahasa, file format, manipulasi string

Membaca data_mahasiswa.csv (dari Soal 1 C) dan:
  1. Menampilkan data dengan rapi
  2. Menghitung rata-rata nilai akhir
  3. Mengonversi ke data_mahasiswa.json
"""

import csv
import json
import os
import argparse
import sys

DEFAULT_CSV  = os.path.join(os.path.dirname(__file__), "data_mahasiswa.csv")
DEFAULT_JSON = os.path.join(os.path.dirname(__file__), "data_mahasiswa.json")


# ─────────────────────────────────────────────
#  Baca CSV
# ─────────────────────────────────────────────
def baca_csv(path: str) -> list[dict]:
    """
    Baca file CSV hasil program C.
    Return list of dict dengan tipe data yang sudah dikonversi.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"File CSV '{path}' tidak ditemukan.\n"
                                f"Pastikan sudah menjalankan program C (Soal 1) terlebih dahulu.")
    mahasiswa = []
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                mahasiswa.append({
                    "nama"        : row["Nama"].strip(),
                    "nim"         : row["NIM"].strip(),
                    "nilai_tugas" : float(row["Tugas"]),
                    "nilai_uts"   : float(row["UTS"]),
                    "nilai_uas"   : float(row["UAS"]),
                    "nilai_akhir" : float(row["NilaiAkhir"]),
                    "mutu"        : row["Mutu"].strip(),
                })
            except (KeyError, ValueError) as e:
                print(f"  [WARN] Baris dilewati karena format tidak valid: {e}")
    return mahasiswa


# ─────────────────────────────────────────────
#  Tampilkan Tabel
# ─────────────────────────────────────────────
def tampilkan_tabel(data: list[dict]) -> None:
    """Cetak data mahasiswa dalam format tabel rapi."""
    if not data:
        print("  (Tidak ada data)")
        return

    print("\n" + "=" * 70)
    print("  DATA MAHASISWA — Dibaca dari CSV")
    print("=" * 70)
    print(f"  {'No':<4} {'Nama':<22} {'NIM':<12} "
          f"{'Tugas':>6} {'UTS':>6} {'UAS':>6} {'N.Akhir':>8} {'Mutu':>5}")
    print("  " + "-" * 66)

    for i, m in enumerate(data, 1):
        print(f"  {i:<4} {m['nama']:<22} {m['nim']:<12} "
              f"{m['nilai_tugas']:>6.1f} {m['nilai_uts']:>6.1f} "
              f"{m['nilai_uas']:>6.1f} {m['nilai_akhir']:>8.2f} {m['mutu']:>5}")

    print("  " + "-" * 66)
    rata = sum(m["nilai_akhir"] for m in data) / len(data)
    print(f"  {'Rata-rata Nilai Akhir:':<50} {rata:>8.2f}")
    print("=" * 70 + "\n")


# ─────────────────────────────────────────────
#  Hitung Rata-rata
# ─────────────────────────────────────────────
def rata_rata_nilai_akhir(data: list[dict]) -> float:
    if not data:
        return 0.0
    return sum(m["nilai_akhir"] for m in data) / len(data)


# ─────────────────────────────────────────────
#  Konversi ke JSON
# ─────────────────────────────────────────────
def simpan_json(data: list[dict], path: str) -> None:
    """
    Simpan data ke JSON.
    Format: [{"nama":..., "nim":..., "nilai_akhir":..., "mutu":...}, ...]
    """
    # Format sesuai contoh di soal
    output = [
        {
            "nama"        : m["nama"],
            "nim"         : m["nim"],
            "nilai_tugas" : m["nilai_tugas"],
            "nilai_uts"   : m["nilai_uts"],
            "nilai_uas"   : m["nilai_uas"],
            "nilai_akhir" : m["nilai_akhir"],
            "mutu"        : m["mutu"],
        }
        for m in data
    ]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"  [OK] Data berhasil dikonversi ke '{path}'")


# ─────────────────────────────────────────────
#  Main
# ─────────────────────────────────────────────
def parse_args():
    parser = argparse.ArgumentParser(
        description="Konversi data_mahasiswa.csv → JSON (Soal 4 UTS)"
    )
    parser.add_argument("--csv",  default=DEFAULT_CSV,
                        help="Path file CSV input (default: data_mahasiswa.csv)")
    parser.add_argument("--json", default=DEFAULT_JSON,
                        help="Path file JSON output (default: data_mahasiswa.json)")
    return parser.parse_args()


def main():
    args = parse_args()

    print(f"\n  Membaca CSV dari: '{args.csv}'")
    try:
        data = baca_csv(args.csv)
    except FileNotFoundError as e:
        print(f"  [ERROR] {e}")
        sys.exit(1)

    if not data:
        print("  [ERROR] Tidak ada data valid di CSV.")
        sys.exit(1)

    print(f"  {len(data)} data mahasiswa berhasil dibaca.\n")

    tampilkan_tabel(data)

    rata = rata_rata_nilai_akhir(data)
    print(f"  Rata-rata Nilai Akhir Semua Mahasiswa: {rata:.2f}\n")

    simpan_json(data, args.json)

    # Preview JSON
    print("\n  Preview JSON (3 entri pertama):")
    print("  " + json.dumps(
        [{"nama": d["nama"], "nim": d["nim"],
          "nilai_akhir": d["nilai_akhir"], "mutu": d["mutu"]}
         for d in data[:3]],
        indent=4, ensure_ascii=False
    ).replace("\n", "\n  "))


if __name__ == "__main__":
    main()
