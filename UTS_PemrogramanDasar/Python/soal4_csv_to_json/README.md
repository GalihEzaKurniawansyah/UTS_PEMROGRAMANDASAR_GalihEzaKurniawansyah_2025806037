# 🔄 Soal 4 — Konversi Data Antar Format (C ↔ Python)

## Deskripsi
Membaca file CSV hasil program C (Soal 1) dan mengkonversinya ke JSON.

## Fitur
- Baca `data_mahasiswa.csv` dari program C
- Tampilkan data dalam tabel rapi
- Hitung rata-rata nilai akhir semua mahasiswa
- Konversi ke `data_mahasiswa.json`
- Dukungan argparse untuk path kustom

## Cara Jalankan
```bash
# Default
python3 convert.py

# Custom path
python3 convert.py --csv ../../C/soal1_data_mahasiswa/data_mahasiswa.csv
```

## Contoh JSON Output
```json
[
  {"nama": "Rina Andriani", "nim": "2310001", "nilai_akhir": 85.5, "mutu": "A"},
  {"nama": "Doni Kurniawan", "nim": "2310002", "nilai_akhir": 62.5, "mutu": "C"}
]
```
