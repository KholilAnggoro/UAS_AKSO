"""Modul tugas proyek SO. Fungsi di file ini di-import oleh process worker."""
import hashlib
import random
import urllib.request


# ================= W1: unduh satu file =================
def unduh(i, port):
    """Unduh file ke-i dari server lokal, kembalikan hash SHA-256 isinya."""
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/file/{i}", timeout=60) as resp:
        data = resp.read()
    return hashlib.sha256(data).hexdigest()


# ================= W2: olah satu gambar =================
def buat_gambar(i, seed, sisi):
    """ Gambar RGB sintetis yang deterministik: list baris berisi tuple (r, g, b)."""
    rng = random.Random(seed * 100_003 + i)
    cx, cy = rng.randrange(sisi), rng.randrange(sisi)
    skala = 255 / sisi
    gambar = []
    for y in range(sisi):
        baris = []
        for x in range(sisi):
            v = max(0, 255 - int((abs(x - cx) + abs(y - cy)) * skala))
            baris.append(((v + rng.randrange(48)) % 256,
                          (v // 2 + rng.randrange(48)) % 256,
                          (255 - v + rng.randrange(48)) % 256))
        gambar.append(baris)
    return gambar


def grayscale(gambar):
    hasil = []
    for baris in gambar:
        baris_baru = []

        for r, g, b in baris:
            nilai = int(0.299*r + 0.587*g + 0.114*b)
            baris_baru.append(nilai)

        hasil.append(baris_baru)

    return hasil


def operasi_tambahan(gray):
    """Blur rata-rata 3x3."""
    tinggi = len(gray)
    lebar = len(gray[0])
    hasil = []

    for y in range(tinggi):
        baris_baru = []

        for x in range(lebar):
            total = 0
            jumlah = 0

            for dy in [-1, 0, 1]:
                for dx in [-1, 0, 1]:
                    yy = y + dy
                    xx = x + dx

                    if 0 <= yy < tinggi and 0 <= xx < lebar:
                        total += gray[yy][xx]
                        jumlah += 1

            rata_rata = total // jumlah
            baris_baru.append(rata_rata)

        hasil.append(baris_baru)

    return hasil

def threshold(gray, ambang):
    hasil = []
    for baris in gray:
        baris_baru = []
        for nilai in baris:
            if nilai >= ambang:
                baris_baru.append(255)
            else:
                baris_baru.append(0)

        hasil.append(baris_baru)

    return hasil


def olah_gambar(i, seed, sisi, ambang):
    """[DISEDIAKAN] Pipeline lengkap W2. Mengembalikan hash hasil agar keluaran antarvarian bisa dibandingkan."""
    g = grayscale(buat_gambar(i, seed, sisi))
    g = operasi_tambahan(g)
    biner = threshold(g, ambang)
    return hashlib.sha256(bytes(v for baris in biner for v in baris)).hexdigest()
