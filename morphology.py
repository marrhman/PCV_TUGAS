import cv2
import numpy as np

# 5-morphology.py = erosi, dilasi, opening, closing (serta eksplorasi lanjutan)

abu = cv2.imread("image.jpg", cv2.IMREAD_GRAYSCALE)
if abu is None:
    raise FileNotFoundError("Gambar 'image.jpg' tidak ditemukan atau gagal dibaca.")

print("Ukuran gambar (grayscale):", abu.shape)
print("Tipe data gambar:", abu.dtype)

# ubah ke citra biner sebagai input utama operasi morfologi biner
_, biner = cv2.threshold(abu, 127, 255, cv2.THRESH_BINARY) # 127 nilai threshold contoh awal

# ---------- Structuring Element (SE) ----------
# gunakan fungsi bawaan agar bentuk dan ukuran SE konsisten
kotak = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
salib = cv2.getStructuringElement(cv2.MORPH_CROSS, (5, 5))
elips = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
garis = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 1))  # mendatar

# ---------- Operasi Dasar: Erosi dan Dilasi ----------
# erosi mengikis batas objek terang (fg = 255)
erosi = cv2.erode(biner, elips, iterations=1)

# dilasi menebalkan batas objek terang (fg = 255)
dilasi = cv2.dilate(biner, elips, iterations=1)

# ---------- Opening dan Closing ----------
# opening = erosi lalu dilasi -> menghilangkan bintik terang kecil
opening = cv2.morphologyEx(biner, cv2.MORPH_OPEN, elips)

# closing = dilasi lalu erosi -> menutup lubang gelap kecil di dalam objek
closing = cv2.morphologyEx(biner, cv2.MORPH_CLOSE, elips)

# contoh efek SE memanjang (mendatar) pada opening
opening_garis = cv2.morphologyEx(biner, cv2.MORPH_OPEN, garis)

# ---------- Top-hat dan Black-hat (pada citra grayscale) ----------
# SE harus LEBIH BESAR daripada objek yang ingin dipertahankan
se_besar = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))

tophat = cv2.morphologyEx(abu, cv2.MORPH_TOPHAT, se_besar)      # detail terang
blackhat = cv2.morphologyEx(abu, cv2.MORPH_BLACKHAT, se_besar)  # detail gelap

_, biner_tophat = cv2.threshold(tophat, 30, 255, cv2.THRESH_BINARY)

# ---------- Hit-or-Miss: Mencari Pola Tertentu ----------
# 1 = harus objek, -1 = harus latar, 0 = tidak dipedulikan
pola = np.array([
    [-1, -1, -1],
    [-1,  1, -1],
    [-1, -1, -1]
], dtype=np.int8)
hitmiss = cv2.morphologyEx(biner, cv2.MORPH_HITMISS, pola)

# ---------- TAMPILAN ----------
cv2.imshow("Grayscale Awal", abu)
cv2.imshow("Biner", biner)
cv2.imshow("Erosi (Elips 5x5)", erosi)
cv2.imshow("Dilasi (Elips 5x5)", dilasi)
cv2.imshow("Opening (Elips 5x5)", opening)
cv2.imshow("Closing (Elips 5x5)", closing)
cv2.imshow("Opening (Garis 25x1)", opening_garis)
cv2.imshow("Top-Hat", tophat)
cv2.imshow("Black-Hat", blackhat)
cv2.imshow("Biner Top-Hat", biner_tophat)
cv2.imshow("Hit-or-Miss", hitmiss)

cv2.waitKey(0)
cv2.destroyAllWindows()
