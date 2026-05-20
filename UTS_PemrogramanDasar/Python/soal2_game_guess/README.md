# 🎮 Soal 2 — Game "Guess Battle" (Python)

## Deskripsi
Game tebak angka berbasis multi-level dan multi-player dengan login pemain.

## Fitur
- Login pemain, skor disimpan di `scores.json`
- 3 level: Level 1 (1-10, 3 percobaan), Level 2 (1-50, 5 percobaan), Level 3 (1-100, 7 percobaan)
- Skor dihitung berdasarkan sisa percobaan: `level × 50 + sisa × 10`
- Simpan skor tertinggi per pemain ke JSON
- Tampilkan Top 5 pemain terbaik
- Warna terminal dengan `colorama`

## Struktur File
```
soal2_game_guess/
├── main.py         # Entry point + menu utama
├── game.py         # Logika game per level
├── scoreboard.py   # Load/save/tampilkan skor
├── scores.json     # Database skor pemain
└── README.md
```

## Cara Jalankan
```bash
pip install colorama
python3 main.py
```

## Contoh Output Skor
```
  ╔══════════════════════════════╗
  ║       🏆 TOP 5 SCORE 🏆      ║
  ╚══════════════════════════════╝
  🥇  Rina                   230 pts
  🥈  Budi                   200 pts
  🥉  Dinda                  170 pts
```
