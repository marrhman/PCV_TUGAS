import cv2
import numpy as np

# 4-model-warna.py = konversi RGB, CMYK, HSI, HSV

bgr = cv2.imread("image.jpg")
if bgr is None:
    raise FileNotFoundError("Gambar 'image.jpg' tidak ditemukan atau gagal dibaca.")

# OpenCV membaca dalam format BGR, ubah ke RGB agar urutan kanal jelas
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
print("Ukuran gambar (RGB):", rgb.shape)
print("Tipe data gambar:", rgb.dtype)

# ---------- RGB ----------
kanal_r, kanal_g, kanal_b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
abu = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)  # memakai bobot BT.601

# versi manual, hasilnya sama
abu_manual = (0.299 * kanal_r + 0.587 * kanal_g + 0.114 * kanal_b).astype(np.uint8)

# ---------- CMYK ----------
def rgb_ke_cmyk(citra_rgb):
    f = citra_rgb.astype(np.float64) / 255.0
    r, g, b = f[:, :, 0], f[:, :, 1], f[:, :, 2]

    # K = 1 - max(R, G, B)
    k = 1.0 - np.maximum(np.maximum(r, g), b)
    penyebut_cmy = 1.0 - k

    # hindari pembagian dengan nol saat piksel hitam murni (K == 1)
    c = np.where(penyebut_cmy > 1e-12, (1.0 - r - k) / np.where(penyebut_cmy > 1e-12, penyebut_cmy, 1.0), 0.0)
    m = np.where(penyebut_cmy > 1e-12, (1.0 - g - k) / np.where(penyebut_cmy > 1e-12, penyebut_cmy, 1.0), 0.0)
    y = np.where(penyebut_cmy > 1e-12, (1.0 - b - k) / np.where(penyebut_cmy > 1e-12, penyebut_cmy, 1.0), 0.0)

    cmyk_uint8 = (np.stack([c, m, y, k], axis=-1) * 255.0).clip(0, 255).astype(np.uint8)
    return c, m, y, k, cmyk_uint8

c, m, y, k, cmyk_visual = rgb_ke_cmyk(rgb)
print(f"CMYK rata-rata -> C: {c.mean():.2f}, M: {m.mean():.2f}, Y: {y.mean():.2f}, K: {k.mean():.2f}")

# ---------- HSI ----------
def rgb_ke_hsi(citra_rgb):
    f = citra_rgb.astype(np.float64) / 255.0
    R, G, B = f[:, :, 0], f[:, :, 1], f[:, :, 2]

    pembilang = 0.5 * ((R - G) + (R - B))
    penyebut = np.sqrt((R - G) ** 2 + (R - B) * (G - B))
    # bagi dengan aman, lalu jepit supaya arccos tidak gagal
    rasio = np.divide(pembilang, penyebut, out=np.zeros_like(pembilang), where=penyebut > 1e-12)
    theta = np.degrees(np.arccos(np.clip(rasio, -1.0, 1.0)))
    H = np.where(B <= G, theta, 360.0 - theta)

    jumlah = R + G + B
    min_rgb = np.minimum(np.minimum(R, G), B)
    # saturasi bernilai 0 jika intensitas total 0 (hitam murni)
    S = np.where(jumlah > 1e-12, 1.0 - (3.0 * min_rgb / np.where(jumlah > 1e-12, jumlah, 1.0)), 0.0)
    I = jumlah / 3.0

    # konversi ke skala 0-255 untuk keperluan tampilan visualisasi
    hsi_visual = np.stack([
        (H / 360.0) * 255.0,
        S * 255.0,
        I * 255.0
    ], axis=-1).clip(0, 255).astype(np.uint8)
    return H, S, I, hsi_visual

H_hsi, S_hsi, I_hsi, hsi_visual = rgb_ke_hsi(rgb)
print(f"HSI rentang -> H: [{H_hsi.min():.1f}, {H_hsi.max():.1f}] deg, S: [{S_hsi.min():.2f}, {S_hsi.max():.2f}], I: [{I_hsi.min():.2f}, {I_hsi.max():.2f}]")

# ---------- HSV ----------
# Rentang HSV di OpenCV: H [0..179], S [0..255], V [0..255]
hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
print("Nilai maksimum H pada OpenCV HSV:", h.max())  # 179, bukan 360

# batas warna merah bata: 10 derajat -> 5 pada skala OpenCV
bawah = np.array([0, 50, 50])
atas = np.array([15, 255, 255])
mask = cv2.inRange(hsv, bawah, atas) # bawah dan atas merupakan contoh range awal

# ---------- TAMPILAN ----------
# cv2.imshow mengharapkan format BGR untuk citra berwarna
cv2.imshow("RGB Asli", cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
cv2.imshow("Grayscale (BT.601)", abu)
cv2.imshow("CMYK (Visualisasi 8-bit)", cv2.cvtColor(cmyk_visual[:, :, :3], cv2.COLOR_RGB2BGR))
cv2.imshow("HSI (Visualisasi 8-bit)", cv2.cvtColor(hsi_visual, cv2.COLOR_RGB2BGR))
cv2.imshow("HSV (Konversi OpenCV)", hsv)
cv2.imshow("Mask Warna", mask)

cv2.waitKey(0)
cv2.destroyAllWindows()
