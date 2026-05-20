# Soal 4 — Bagian C

Soal 4 bagian C menggunakan output dari Soal 1.

File `data_mahasiswa.csv` dihasilkan oleh program C di `../soal1_data_mahasiswa/`.

Konversi CSV → JSON dilakukan oleh script Python di:
`../../Python/soal4_csv_to_json/convert.py`

## Cara Jalankan
```bash
# 1. Generate CSV dari Soal 1
cd ../soal1_data_mahasiswa
gcc main.c linked_list.c -o program
./program   # pilih menu 5 (Simpan ke CSV) atau 0 (Keluar)

# 2. Konversi ke JSON dengan Python
cd ../../Python/soal4_csv_to_json
python3 convert.py --csv ../../C/soal1_data_mahasiswa/data_mahasiswa.csv
```
