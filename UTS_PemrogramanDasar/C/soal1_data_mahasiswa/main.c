#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "linked_list.h"

#define CSV_FILE "data_mahasiswa.csv"

// =============================================
//  Tampilkan Menu Utama
// =============================================
void tampilkan_menu() {
    printf("\n");
    printf("  +======================================+\n");
    printf("  |    SISTEM DATA MAHASISWA v1.0        |\n");
    printf("  |    Pemrograman Dasar - UTS 2025      |\n");
    printf("  +======================================+\n");
    printf("  |  1. Tambah Data Mahasiswa            |\n");
    printf("  |  2. Tampilkan Semua Data             |\n");
    printf("  |  3. Cari Mahasiswa (NIM)             |\n");
    printf("  |  4. Hapus Mahasiswa (NIM)            |\n");
    printf("  |  5. Simpan ke CSV                    |\n");
    printf("  |  0. Keluar                           |\n");
    printf("  +======================================+\n");
    printf("  Pilihan: ");
}

// =============================================
//  Input Satu Data Mahasiswa
// =============================================
void input_mahasiswa(Mahasiswa **head) {
    char nama[MAX_NAME], nim[MAX_NIM];
    float tugas, uts, uas;

    printf("\n  === TAMBAH DATA MAHASISWA ===\n");
    printf("  Nama    : ");
    fflush(stdout);
    if (fgets(nama, sizeof(nama), stdin) == NULL) return;
    nama[strcspn(nama, "\n")] = '\0';

    printf("  NIM     : ");
    fflush(stdout);
    if (fgets(nim, sizeof(nim), stdin) == NULL) return;
    nim[strcspn(nim, "\n")] = '\0';

    // Cek NIM duplikat
    if (search_mahasiswa(*head, nim) != NULL) {
        printf("  [!] NIM '%s' sudah terdaftar.\n", nim);
        return;
    }

    printf("  Nilai Tugas (0-100): ");
    if (scanf("%f", &tugas) != 1) { while(getchar()!='\n'); return; }
    printf("  Nilai UTS   (0-100): ");
    if (scanf("%f", &uts) != 1)   { while(getchar()!='\n'); return; }
    printf("  Nilai UAS   (0-100): ");
    if (scanf("%f", &uas) != 1)   { while(getchar()!='\n'); return; }
    while (getchar() != '\n'); // flush newline

    if (tugas < 0 || tugas > 100 || uts < 0 || uts > 100 || uas < 0 || uas > 100) {
        printf("  [!] Nilai harus antara 0-100.\n");
        return;
    }

    add_mahasiswa(head, nama, nim, tugas, uts, uas);

    float na = hitung_nilai_akhir(tugas, uts, uas);
    char  mu = hitung_mutu(na);
    printf("  [OK] Data '%s' ditambahkan. Nilai Akhir: %.2f (%c)\n", nama, na, mu);
}

// =============================================
//  Cari dan Tampilkan Mahasiswa
// =============================================
void cari_mahasiswa(Mahasiswa *head) {
    char nim[MAX_NIM];
    printf("\n  === CARI MAHASISWA ===\n");
    printf("  Masukkan NIM: ");
    fflush(stdout);
    if (fgets(nim, sizeof(nim), stdin) == NULL) return;
    nim[strcspn(nim, "\n")] = '\0';

    Mahasiswa *m = search_mahasiswa(head, nim);
    if (m == NULL) {
        printf("  [!] Mahasiswa dengan NIM '%s' tidak ditemukan.\n", nim);
        return;
    }

    printf("\n  %-10s: %s\n",    "Nama",        m->nama);
    printf("  %-10s: %s\n",     "NIM",         m->nim);
    printf("  %-10s: %.1f\n",   "Tugas",       m->nilai_tugas);
    printf("  %-10s: %.1f\n",   "UTS",         m->nilai_uts);
    printf("  %-10s: %.1f\n",   "UAS",         m->nilai_uas);
    printf("  %-10s: %.2f\n",   "Nilai Akhir", m->nilai_akhir);
    printf("  %-10s: %c\n",     "Mutu",        m->mutu);
}

// =============================================
//  Hapus Mahasiswa Berdasarkan NIM
// =============================================
void hapus_mahasiswa(Mahasiswa **head) {
    char nim[MAX_NIM];
    printf("\n  === HAPUS MAHASISWA ===\n");
    printf("  Masukkan NIM yang akan dihapus: ");
    fflush(stdout);
    if (fgets(nim, sizeof(nim), stdin) == NULL) return;
    nim[strcspn(nim, "\n")] = '\0';

    Mahasiswa *m = search_mahasiswa(*head, nim);
    if (m == NULL) {
        printf("  [!] NIM '%s' tidak ditemukan.\n", nim);
        return;
    }

    printf("  Yakin hapus '%s' (NIM: %s)? (y/n): ", m->nama, m->nim);
    char konfirm;
    scanf(" %c", &konfirm);
    while (getchar() != '\n');

    if (konfirm == 'y' || konfirm == 'Y') {
        int hasil = delete_mahasiswa(head, nim);
        if (hasil) printf("  [OK] Data berhasil dihapus dan memori dibebaskan.\n");
    } else {
        printf("  [!] Penghapusan dibatalkan.\n");
    }
}

// =============================================
//  Muat Data Contoh Awal
// =============================================
void load_data_contoh(Mahasiswa **head) {
    add_mahasiswa(head, "Rina Andriani",    "2310001", 80, 85, 90);
    add_mahasiswa(head, "Doni Kurniawan",   "2310002", 60, 55, 70);
    add_mahasiswa(head, "Siti Rahayu",      "2310003", 75, 70, 80);
    add_mahasiswa(head, "Budi Santoso",     "2310004", 90, 88, 92);
    add_mahasiswa(head, "Dewi Lestari",     "2310005", 50, 45, 60);
    printf("  [OK] 5 data contoh berhasil dimuat.\n");
}

// =============================================
//  MAIN
// =============================================
int main(void) {
    Mahasiswa *head = NULL;
    int pilihan;

    printf("\n  Memuat data contoh awal...\n");
    load_data_contoh(&head);

    while (1) {
        tampilkan_menu();
        if (scanf("%d", &pilihan) != 1) {
            while (getchar() != '\n');
            continue;
        }
        while (getchar() != '\n'); // flush

        switch (pilihan) {
            case 1:
                input_mahasiswa(&head);
                break;
            case 2:
                printf("\n  === DAFTAR SEMUA MAHASISWA ===");
                print_mahasiswa(head);
                break;
            case 3:
                cari_mahasiswa(head);
                break;
            case 4:
                hapus_mahasiswa(&head);
                break;
            case 5:
                save_to_csv(head, CSV_FILE);
                break;
            case 0:
                printf("\n  Menyimpan data sebelum keluar...\n");
                save_to_csv(head, CSV_FILE);
                printf("  Membebaskan memori...\n");
                free_list(&head);
                printf("  Terima kasih. Program selesai.\n\n");
                return 0;
            default:
                printf("  [!] Pilihan tidak valid.\n");
        }
    }

    return 0;
}
