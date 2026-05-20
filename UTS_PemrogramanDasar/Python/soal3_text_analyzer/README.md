# 🧠 Soal 3 — Analisis Teks Otomatis (Python)

## Deskripsi
Program analisis file `.txt` yang menghasilkan laporan statistik lengkap.

## Fitur
- Hitung jumlah baris, kata, vokal, konsonan
- 5 kata paling sering muncul
- Grafik frekuensi kata ASCII
- Output ke `report.txt`
- Modular: `analyzer.py` + `utils.py`
- Dukungan `argparse` (CLI parameter)

## Struktur File
```
soal3_text_analyzer/
├── main.py       # Entry point + argparse
├── analyzer.py   # Fungsi analisis utama
├── utils.py      # Fungsi-fungsi bantu (hitung, grafik)
├── input.txt     # File teks input
├── report.txt    # Output laporan (auto-generated)
└── README.md
```

## Cara Jalankan
```bash
# Default (input.txt → report.txt)
python3 main.py

# Custom file
python3 main.py --file artikel.txt --output laporan.txt
```

## Contoh Output
```
====================================================
         LAPORAN ANALISIS TEKS
====================================================
  Jumlah Baris   : 23
  Jumlah Kata    : 222
  Huruf Vokal    : 571
  Huruf Konsonan : 869

  GRAFIK FREKUENSI KATA:
  dan                  ##############################  (14)
  pemrograman          #########################       (12)
  adalah               #################               (8)
```
