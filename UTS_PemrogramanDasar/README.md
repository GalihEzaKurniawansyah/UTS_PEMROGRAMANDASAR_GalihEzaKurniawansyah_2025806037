# 🧠 UTS Pemrograman Dasar (C & Python)

## 👤 Identitas

| Field      | Isi                          |
|------------|------------------------------|
| Nama       | [Nama Lengkap]               |
| NIM        | [NIM Anda]                   |
| Kelas      | 2 Pagi                       |
| Dosen      | Rintis Mardika Sunarto       |
| Repository | [link GitHub repo]           |

---

## 📚 Deskripsi

Proyek ini adalah Ujian Tengah Semester (UTS) Pemrograman Dasar, yang menggabungkan konsep C dan Python. Mahasiswa diminta membuat beberapa proyek terpisah dengan fitur logika, struktur data, file handling, dan modular programming.

---

## 🧩 Struktur Folder

```
UTS_PemrogramanDasar_Nama_NIM/
│
├── C/
│   ├── soal1_data_mahasiswa/
│   │   ├── main.c
│   │   ├── linked_list.c
│   │   ├── linked_list.h
│   │   ├── data_mahasiswa.csv
│   │   └── README.md
│   └── soal4_csv_json/
│       └── README.md
│
├── Python/
│   ├── soal2_game_guess/
│   │   ├── main.py
│   │   ├── game.py
│   │   ├── scoreboard.py
│   │   ├── scores.json
│   │   └── README.md
│   ├── soal3_text_analyzer/
│   │   ├── main.py
│   │   ├── analyzer.py
│   │   ├── utils.py
│   │   ├── input.txt
│   │   ├── report.txt
│   │   └── README.md
│   └── soal4_csv_to_json/
│       ├── convert.py
│       ├── data_mahasiswa.csv
│       ├── data_mahasiswa.json
│       └── README.md
│
├── test_unit.py      ← Bonus: Unit Test (pytest-compatible)
└── README.md
```

---

## ⚙️ Persiapan Lingkungan

### 🔹 Instalasi C
```bash
# Linux
sudo apt install build-essential
# macOS
brew install gcc
# Windows: install MinGW
gcc --version
```

### 🔹 Instalasi Python
```bash
python3 --version
pip install colorama   # untuk warna terminal di Soal 2
pip install pytest     # untuk bonus unit test
```

---

## 🧠 Soal & Deskripsi Singkat

### 🧩 Soal 1 – Sistem Data Mahasiswa (C)
- Menggunakan `struct`, pointer, linked list dinamis, file CSV
- Fitur: tambah, hapus, cari, tampilkan, dan simpan data
- Rumus nilai akhir: `40% UAS + 30% UTS + 30% Tugas`
- Huruf mutu A–E otomatis

### 🎮 Soal 2 – Game Tebak Angka (Python)
- Login pemain, skor disimpan di `scores.json`
- 3 level dengan jumlah percobaan berbeda
- Skor = `level × 50 + sisa_percobaan × 10`
- Top 5 leaderboard, warna terminal dengan `colorama`

### 🧠 Soal 3 – Analisis Teks (Python)
- Baca `input.txt`, hitung kata, huruf vokal/konsonan, baris
- 5 kata paling sering muncul dengan grafik ASCII
- Output laporan ke `report.txt`
- Modular: `analyzer.py` + `utils.py`, dukungan `argparse`

### 🔄 Soal 4 – Konversi Data (C ↔ Python)
- Baca CSV hasil Soal 1, tampilkan tabel rapi
- Hitung rata-rata nilai akhir
- Konversi ke `data_mahasiswa.json`

---

## 🚀 Cara Menjalankan

### ▶️ Soal 1 (C)
```bash
cd C/soal1_data_mahasiswa
gcc main.c linked_list.c -o program
./program
```

### ▶️ Soal 2 (Python)
```bash
cd Python/soal2_game_guess
pip install colorama
python3 main.py
```

### ▶️ Soal 3 (Python)
```bash
cd Python/soal3_text_analyzer
python3 main.py
# atau dengan argparse:
python3 main.py --file input.txt --output report.txt
```

### ▶️ Soal 4 (Python)
```bash
cd Python/soal4_csv_to_json
python3 convert.py
```

### ▶️ Bonus: Unit Test
```bash
pip install pytest
pytest test_unit.py -v
```

---

## 🏁 Commit History

```
feat: tambah struktur folder dan linked list soal1 (C)
feat: implementasi fungsi add, delete, search dengan pointer
feat: tambah save CSV dan print tabel data mahasiswa
feat: buat game guess battle soal2 - modul game.py
feat: tambah scoreboard.py dengan simpan/load JSON
feat: buat main.py soal2 dengan menu multi-player
feat: buat modul utils.py dan analyzer.py soal3
feat: tambah argparse dan laporan output soal3
feat: buat convert.py soal4 CSV ke JSON
feat: tambah unit test bonus dengan pytest
docs: lengkapi README tiap soal dan root README
```

---

## 💡 Catatan

> Ganti `[Nama Lengkap]`, `[NIM Anda]`, dan `[link GitHub repo]` dengan data diri Anda sebelum dikumpulkan.
