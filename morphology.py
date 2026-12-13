import cv2
import numpy as np

# Memilih Structuring Element
# jangan mengetik matriksnya sendiri, pakai fungsi bawaan
kotak = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
salib = cv2.getStructuringElement(cv2.MORPH_CROSS, (5, 5))
elips = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
garis = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 1)) # mendatar

hasil = cv2.morphologyEx(biner, cv2.MORPH_OPEN, elips)
hasil = cv2.morphologyEx(biner, cv2.MORPH_CLOSE, elips)

# Top-hat dan Black-hat
# SE harus LEBIH BESAR daripada objek yang ingin dipertahankan
se = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))

tophat = cv2.morphologyEx(abu, cv2.MORPH_TOPHAT, se) # detail terang
blackhat = cv2.morphologyEx(abu, cv2.MORPH_BLACKHAT, se) # detail gelap

_, biner = cv2.threshold(tophat, 30, 255, cv2.THRESH_BINARY) # kini satu ambang cukup

# Hit-or-Miss: Mencari Pola Tertentu
# di OpenCV, cukup satu SE dengan tiga nilai:
# 1 = harus objek, -1 = harus latar, 0 = tidak dipedulikan
pola = np.array([[-1, -1, -1],
                [-1, 1, -1],
                [-1, -1, -1]], np.int8)
hasil = cv2.morphologyEx(biner, cv2.MORPH_HITMISS, pola)
