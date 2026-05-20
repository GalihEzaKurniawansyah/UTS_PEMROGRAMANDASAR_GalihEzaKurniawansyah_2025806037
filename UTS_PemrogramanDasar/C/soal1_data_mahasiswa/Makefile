# ================================================
#  Makefile - Sistem Data Mahasiswa
#  Cara pakai:
#    make        -> compile program
#    make run    -> compile + langsung jalankan
#    make clean  -> hapus file hasil compile
# ================================================

CC      = gcc
CFLAGS  = -Wall -Wextra -std=c99
TARGET  = program
SRCS    = main.c linked_list.c

all: $(TARGET)

$(TARGET): $(SRCS) linked_list.h
	$(CC) $(CFLAGS) $(SRCS) -o $(TARGET)
	@echo "[OK] Kompilasi berhasil! Jalankan dengan: ./$(TARGET)"

run: $(TARGET)
	./$(TARGET)

clean:
	rm -f $(TARGET) $(TARGET).exe *.o
	@echo "[OK] File hasil kompilasi dihapus."
