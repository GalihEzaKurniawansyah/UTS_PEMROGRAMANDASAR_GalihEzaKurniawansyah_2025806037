#ifndef LINKED_LIST_H
#define LINKED_LIST_H

// =============================================
//  Sistem Data Mahasiswa - Header
// =============================================

#define MAX_NAME 100
#define MAX_NIM  20

typedef struct Mahasiswa {
    char nama[MAX_NAME];
    char nim[MAX_NIM];
    float nilai_tugas;
    float nilai_uts;
    float nilai_uas;
    float nilai_akhir;
    char  mutu;
    struct Mahasiswa *next;
} Mahasiswa;

// Fungsi-fungsi utama
Mahasiswa* buat_mahasiswa(const char *nama, const char *nim,
                           float tugas, float uts, float uas);
void       add_mahasiswa(Mahasiswa **head, const char *nama, const char *nim,
                          float tugas, float uts, float uas);
Mahasiswa* search_mahasiswa(Mahasiswa *head, const char *nim);
int        delete_mahasiswa(Mahasiswa **head, const char *nim);
void       print_mahasiswa(Mahasiswa *head);
void       save_to_csv(Mahasiswa *head, const char *filename);
void       free_list(Mahasiswa **head);

// Helper
float hitung_nilai_akhir(float tugas, float uts, float uas);
char  hitung_mutu(float nilai_akhir);

#endif // LINKED_LIST_H
