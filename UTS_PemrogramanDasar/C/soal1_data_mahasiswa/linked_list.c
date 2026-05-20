#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "linked_list.h"

// =============================================
//  Helper: Hitung Nilai Akhir
//  Rumus: 40% UAS + 30% UTS + 30% Tugas
// =============================================
float hitung_nilai_akhir(float tugas, float uts, float uas) {
    return (0.30f * tugas) + (0.30f * uts) + (0.40f * uas);
}

// =============================================
//  Helper: Hitung Huruf Mutu
// =============================================
char hitung_mutu(float nilai_akhir) {
    if (nilai_akhir >= 85) return 'A';
    if (nilai_akhir >= 70) return 'B';
    if (nilai_akhir >= 55) return 'C';
    if (nilai_akhir >= 40) return 'D';
    return 'E';
}

// =============================================
//  Buat Node Mahasiswa Baru (malloc)
// =============================================
Mahasiswa* buat_mahasiswa(const char *nama, const char *nim,
                           float tugas, float uts, float uas) {
    Mahasiswa *baru = (Mahasiswa *)malloc(sizeof(Mahasiswa));
    if (!baru) {
        fprintf(stderr, "ERROR: Gagal alokasi memori.\n");
        return NULL;
    }

    strncpy(baru->nama, nama, MAX_NAME - 1);
    baru->nama[MAX_NAME - 1] = '\0';
    strncpy(baru->nim, nim, MAX_NIM - 1);
    baru->nim[MAX_NIM - 1] = '\0';

    baru->nilai_tugas  = tugas;
    baru->nilai_uts    = uts;
    baru->nilai_uas    = uas;
    baru->nilai_akhir  = hitung_nilai_akhir(tugas, uts, uas);
    baru->mutu         = hitung_mutu(baru->nilai_akhir);
    baru->next         = NULL;

    return baru;
}

// =============================================
//  Tambah Mahasiswa ke Linked List (append)
// =============================================
void add_mahasiswa(Mahasiswa **head, const char *nama, const char *nim,
                   float tugas, float uts, float uas) {
    Mahasiswa *baru = buat_mahasiswa(nama, nim, tugas, uts, uas);
    if (!baru) return;

    if (*head == NULL) {
        *head = baru;
        return;
    }

    Mahasiswa *curr = *head;
    while (curr->next != NULL) curr = curr->next;
    curr->next = baru;
}

// =============================================
//  Cari Mahasiswa Berdasarkan NIM
// =============================================
Mahasiswa* search_mahasiswa(Mahasiswa *head, const char *nim) {
    Mahasiswa *curr = head;
    while (curr != NULL) {
        if (strcmp(curr->nim, nim) == 0) return curr;
        curr = curr->next;
    }
    return NULL;
}

// =============================================
//  Hapus Mahasiswa Berdasarkan NIM (free memori)
// =============================================
int delete_mahasiswa(Mahasiswa **head, const char *nim) {
    if (*head == NULL) return 0;

    // Kasus: node pertama
    if (strcmp((*head)->nim, nim) == 0) {
        Mahasiswa *temp = *head;
        *head = (*head)->next;
        free(temp);
        return 1;
    }

    Mahasiswa *prev = *head;
    Mahasiswa *curr = (*head)->next;
    while (curr != NULL) {
        if (strcmp(curr->nim, nim) == 0) {
            prev->next = curr->next;
            free(curr);
            return 1;
        }
        prev = curr;
        curr = curr->next;
    }
    return 0; // tidak ditemukan
}

// =============================================
//  Tampilkan Tabel Data ke Layar
// =============================================
void print_mahasiswa(Mahasiswa *head) {
    if (head == NULL) {
        printf("  [Tidak ada data mahasiswa]\n");
        return;
    }

    printf("\n");
    printf("  %-20s %-12s %6s %6s %6s %10s %5s\n",
           "Nama", "NIM", "Tugas", "UTS", "UAS", "NilaiAkhir", "Mutu");
    printf("  ");
    for (int i = 0; i < 72; i++) printf("-");
    printf("\n");

    Mahasiswa *curr = head;
    while (curr != NULL) {
        printf("  %-20s %-12s %6.1f %6.1f %6.1f %10.2f %5c\n",
               curr->nama, curr->nim,
               curr->nilai_tugas, curr->nilai_uts, curr->nilai_uas,
               curr->nilai_akhir, curr->mutu);
        curr = curr->next;
    }
    printf("\n");
}

// =============================================
//  Simpan Data ke File CSV
// =============================================
void save_to_csv(Mahasiswa *head, const char *filename) {
    FILE *f = fopen(filename, "w");
    if (!f) {
        fprintf(stderr, "ERROR: Tidak dapat membuka file '%s'\n", filename);
        return;
    }

    // Header CSV
    fprintf(f, "Nama,NIM,Tugas,UTS,UAS,NilaiAkhir,Mutu\n");

    Mahasiswa *curr = head;
    while (curr != NULL) {
        fprintf(f, "%s,%s,%.1f,%.1f,%.1f,%.2f,%c\n",
                curr->nama, curr->nim,
                curr->nilai_tugas, curr->nilai_uts, curr->nilai_uas,
                curr->nilai_akhir, curr->mutu);
        curr = curr->next;
    }

    fclose(f);
    printf("  [OK] Data berhasil disimpan ke '%s'\n", filename);
}

// =============================================
//  Bebaskan Seluruh Memori Linked List
// =============================================
void free_list(Mahasiswa **head) {
    Mahasiswa *curr = *head;
    while (curr != NULL) {
        Mahasiswa *temp = curr;
        curr = curr->next;
        free(temp);
    }
    *head = NULL;
}
