import cv2
import numpy as np

abu = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY) # memakai bobot BT.601

# versi manual, hasilnya sama
abu_manual = (0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]).astype(np.uint8)

# konversi RGB ke HSI
def rgb_ke_hsi(rgb):
    f = rgb.astype(np.float64) / 255.0
    R, G, B = f[:, :, 0], f[:, :, 1], f[:, :, 2]

    pembilang = 0.5 * ((R - G) + (R - B))
    penyebut = np.sqrt((R - G) ** 2 + (R - B) * (G - B))
    # bagi dengan aman, lalu jepit supaya arccos tidak gagal
    rasio = np.divide(pembilang, penyebut, out=np.zeros_like(pembilang), where=penyebut > 1e-12) 
    theta = np.degrees(np.arccos(np.clip(rasio, -1.0, 1.0)))
    H = np.where(B <= G, theta, 360.0 - theta)

    jumlah = R + G + B
    S = 1 - 3 * np.minimum(np.minimum(R, G), B) / np.where(jumlah == 0, 1, jumlah)
    I = jumlah / 3.0
    return H, S, I

# Rentang HSV di OpenCV
hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
print(h.max()) # 179, bukan 360

# batas warna merah bata: 10 derajat -> 5 pada skala OpenCV
bawah = np.array([0, 50, 50])
atas = np.array([15, 255, 255])
mask = cv2.inRange(hsv, bawah, atas)
