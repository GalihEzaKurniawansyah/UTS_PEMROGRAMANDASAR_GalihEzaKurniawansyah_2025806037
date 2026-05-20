# 📚 Soal 1 — Sistem Data Mahasiswa Terintegrasi (C)

**Mata Kuliah**: Pemrograman Dasar  
**UTS Tahun Akademik 2025/2026**

---

## 👤 Identitas

| Field  | Isi                    |
|--------|------------------------|
| Nama   | [Nama Lengkap]         |
| NIM    | [NIM Anda]             |
| Kelas  | 2 Pagi                 |
| Dosen  | Rintis Mardika Sunarto |

---

## 📋 Deskripsi Program

Program manajemen data mahasiswa berbasis **Linked List Dinamis** menggunakan bahasa **C**.

### Fitur:
- ✅ Tambah data mahasiswa (nama, NIM, nilai tugas, UTS, UAS)
- ✅ Simpan data dalam **linked list** dengan alokasi memori dinamis (`malloc`)
- ✅ Hitung **nilai akhir** otomatis: `40% UAS + 30% UTS + 30% Tugas`
- ✅ Hitung **huruf mutu** (A, B, C, D, E)
- ✅ Tampilkan tabel data ke layar
- ✅ Simpan seluruh data ke file `data_mahasiswa.csv`
- ✅ Cari mahasiswa berdasarkan NIM
- ✅ Hapus mahasiswa berdasarkan NIM (memori di-`free()`)

### Rumus Nilai Akhir:
```
Nilai Akhir = (0.30 × Tugas) + (0.30 × UTS) + (0.40 × UAS)
```

### Huruf Mutu:
| Nilai Akhir | Mutu |
|-------------|------|
| ≥ 85        | A    |
| ≥ 70        | B    |
| ≥ 55        | C    |
| ≥ 40        | D    |
| < 40        | E    |

---

## 🏗️ Struktur File

```
soal1_data_mahasiswa/
├── main.c                ← Program utama + menu interaktif
├── linked_list.c         ← Implementasi fungsi linked list
├── linked_list.h         ← Header / deklarasi struct & fungsi
├── Makefile              ← Untuk Linux/macOS (gunakan: make)
├── compile_dan_run.bat   ← Untuk Windows (double-click)
├── data_mahasiswa.csv    ← Output file CSV (auto-generated)
└── README.md
```

---

## ⚙️ Cara Kompilasi & Menjalankan

> ⚠️ **PENTING**: Harus compile `main.c` DAN `linked_list.c` bersamaan!
> Jika hanya compile `main.c` saja akan muncul error "undefined reference".

---

### 🪟 Windows (MinGW / MSYS2)

**Cara 1 — Double-click file batch (paling mudah):**
```
Klik dua kali file: compile_dan_run.bat
```

**Cara 2 — Lewat terminal (CMD / PowerShell / Git Bash):**
```bash
gcc main.c linked_list.c -o program.exe
program.exe
```

**Pastikan GCC sudah terinstall:**
- Download MinGW: https://www.mingw-w64.org/
- Atau install MSYS2: https://www.msys2.org/
- Setelah install, tambahkan ke PATH environment variable

---

### 🐧 Linux
```bash
sudo apt install build-essential   # install gcc jika belum ada
gcc main.c linked_list.c -o program
./program
```

### 🍎 macOS
```bash
brew install gcc
gcc main.c linked_list.c -o program
./program
```

### ⚡ Menggunakan Makefile (Linux/macOS)
```bash
make          # hanya compile
make run      # compile + langsung jalankan
make clean    # hapus file hasil compile
```

---

## 🖥️ Contoh Output

### Tampilan Menu
```
  ╔══════════════════════════════════════╗
  ║    SISTEM DATA MAHASISWA v1.0        ║
  ║    Pemrograman Dasar - UTS 2025      ║
  ╠══════════════════════════════════════╣
  ║  1. Tambah Data Mahasiswa            ║
  ║  2. Tampilkan Semua Data             ║
  ║  3. Cari Mahasiswa (NIM)             ║
  ║  4. Hapus Mahasiswa (NIM)            ║
  ║  5. Simpan ke CSV                   ║
  ║  0. Keluar                          ║
  ╚══════════════════════════════════════╝
```

### Tampilan Tabel Data
```
  Nama                 NIM           Tugas    UTS    UAS  NilaiAkhir  Mutu
  ------------------------------------------------------------------------
  Rina Andriani        2310001        80.0   85.0   90.0       85.50     A
  Doni Kurniawan       2310002        60.0   55.0   70.0       62.50     C
  Siti Rahayu          2310003        75.0   70.0   80.0       75.50     B
  Budi Santoso         2310004        90.0   88.0   92.0       90.20     A
  Dewi Lestari         2310005        50.0   45.0   60.0       52.50     D
```

### File Output `data_mahasiswa.csv`
```
Nama,NIM,Tugas,UTS,UAS,NilaiAkhir,Mutu
Rina Andriani,2310001,80.0,85.0,90.0,85.50,A
Doni Kurniawan,2310002,60.0,55.0,70.0,62.50,C
Siti Rahayu,2310003,75.0,70.0,80.0,75.50,B
Budi Santoso,2310004,90.0,88.0,92.0,90.20,A
Dewi Lestari,2310005,50.0,45.0,60.0,52.50,D
```

---

## 🧠 Konsep yang Digunakan

| Konsep           | Implementasi                               |
|------------------|--------------------------------------------|
| `struct`         | `typedef struct Mahasiswa`                 |
| Pointer          | `Mahasiswa *head`, `Mahasiswa **head`      |
| Dynamic Memory   | `malloc()` saat tambah, `free()` saat hapus |
| Linked List      | Single linked list dengan pointer `next`   |
| File I/O         | `fopen`, `fprintf`, `fclose` → CSV         |
| Fungsi Terpisah  | `add`, `delete`, `search`, `print`, `save` |

---

## 🔁 Commit History

```
feat: tambah struktur linked list dan header mahasiswa
feat: implementasi fungsi add, search, delete dengan pointer
feat: tambah fungsi print tabel dan simpan CSV
feat: tambah menu interaktif di main.c
feat: tambah Makefile dan compile_dan_run.bat untuk kemudahan kompilasi
fix: perbaiki flush buffer stdin setelah scanf
update: tambah data contoh awal saat program dimulai
```
