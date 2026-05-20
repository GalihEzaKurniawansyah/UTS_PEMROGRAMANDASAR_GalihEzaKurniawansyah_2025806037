"""
Bonus: Unit Test dengan pytest
Menguji fungsi-fungsi di Soal 3 dan Soal 4

Cara jalankan:
  pip install pytest
  pytest test_unit.py -v
"""

import sys, os

# ─── Setup path ───
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "Python/soal3_text_analyzer"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "Python/soal4_csv_to_json"))

from utils import (
    bersihkan_kata,
    hitung_baris,
    hitung_kata,
    hitung_vokal_konsonan,
    hitung_frekuensi,
    top_n_kata,
    grafik_ascii,
)

# ─────────────────────────────────────────────
#  TEST: utils.py (Soal 3)
# ─────────────────────────────────────────────

class TestBersihkanKata:
    def test_hapus_tanda_baca(self):
        assert bersihkan_kata("python!") == "python"

    def test_ubah_lowercase(self):
        assert bersihkan_kata("Python") == "python"

    def test_campuran(self):
        assert bersihkan_kata("Hello,") == "hello"

    def test_hanya_angka(self):
        assert bersihkan_kata("123") == ""

    def test_string_kosong(self):
        assert bersihkan_kata("") == ""


class TestHitungBaris:
    def test_satu_baris(self):
        assert hitung_baris("halo dunia") == 1

    def test_dua_baris(self):
        assert hitung_baris("baris satu\nbaris dua") == 2

    def test_baris_kosong(self):
        assert hitung_baris("a\n\nb") == 3

    def test_string_kosong(self):
        assert hitung_baris("") == 1


class TestHitungKata:
    def test_tiga_kata(self):
        assert hitung_kata("satu dua tiga") == 3

    def test_spasi_berlebih(self):
        assert hitung_kata("  satu   dua  ") == 2

    def test_string_kosong(self):
        assert hitung_kata("") == 0


class TestHitungVokalKonsonan:
    def test_vokal(self):
        v, k = hitung_vokal_konsonan("aeiou")
        assert v == 5
        assert k == 0

    def test_konsonan(self):
        v, k = hitung_vokal_konsonan("bcdf")
        assert v == 0
        assert k == 4

    def test_campuran(self):
        v, k = hitung_vokal_konsonan("python")
        # y,t,h,n,p = 5 konsonan; o = 1 vokal
        assert v == 1
        assert k == 5

    def test_case_insensitive(self):
        v1, _ = hitung_vokal_konsonan("A")
        v2, _ = hitung_vokal_konsonan("a")
        assert v1 == v2 == 1


class TestHitungFrekuensi:
    def test_frekuensi_dasar(self):
        freq = hitung_frekuensi("python python belajar")
        assert freq.get("python") == 2
        assert freq.get("belajar") == 1

    def test_abaikan_kata_pendek(self):
        freq = hitung_frekuensi("di dan ke python")
        # "di", "ke" panjang < 3, "dan" tepat 3 boleh masuk
        assert "di" not in freq
        assert "ke" not in freq

    def test_case_insensitive(self):
        freq = hitung_frekuensi("Python python PYTHON")
        assert freq.get("python") == 3


class TestTopNKata:
    def test_top3(self):
        freq = {"python": 5, "belajar": 3, "kode": 2, "program": 1}
        top = top_n_kata(freq, n=3)
        assert len(top) == 3
        assert top[0][0] == "python"

    def test_urutan_descending(self):
        freq = {"a___": 1, "b___": 3, "c___": 2}
        top = top_n_kata(freq, n=3)
        assert top[0][1] >= top[1][1] >= top[2][1]

    def test_kurang_dari_n(self):
        freq = {"satu": 1}
        top = top_n_kata(freq, n=5)
        assert len(top) == 1


class TestGrafikASCII:
    def test_output_berisi_tanda_pagar(self):
        top = [("python", 3), ("belajar", 1)]
        g = grafik_ascii(top)
        assert "#" in g

    def test_kata_muncul_di_grafik(self):
        top = [("hello", 5)]
        g = grafik_ascii(top)
        assert "hello" in g

    def test_list_kosong(self):
        assert grafik_ascii([]) == ""


# ─────────────────────────────────────────────
#  TEST: convert.py (Soal 4) — fungsi rata-rata
# ─────────────────────────────────────────────
from convert import rata_rata_nilai_akhir

class TestRataRata:
    def test_rata_normal(self):
        data = [
            {"nilai_akhir": 80.0},
            {"nilai_akhir": 90.0},
            {"nilai_akhir": 70.0},
        ]
        assert rata_rata_nilai_akhir(data) == 80.0

    def test_satu_data(self):
        data = [{"nilai_akhir": 75.5}]
        assert rata_rata_nilai_akhir(data) == 75.5

    def test_data_kosong(self):
        assert rata_rata_nilai_akhir([]) == 0.0

    def test_presisi_dua_desimal(self):
        data = [{"nilai_akhir": 85.5}, {"nilai_akhir": 62.5}]
        rata = rata_rata_nilai_akhir(data)
        assert abs(rata - 74.0) < 0.01
