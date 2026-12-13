# Tugas Pengolahan Citra dan Video

Kumpulan program sederhana terkait pengolahan citra digital menggunakan Python dan beberapa library. Program disusun bertahap agar sesuai dengan materi mingguan.

## Urutan Program

1. [`intro.py`](#1-intropy) — membaca citra, memisahkan channel warna, serta menerapkan filter warna pada gambar dan video.
2. [`ti-eq.py`](#2-ti-eqpy) — menerapkan transformasi intensitas secara manual, ekualisasi histogram, dan percobaan CLAHE.
3. [`filter-spasial.py`](#3-filter-spasialpy) — mempelajari konvolusi spasial eksplisit serta berbagai filter penghalusan, penajaman, dan gradien tepi.
4. [`model-warna.py`](#4-model-warnapy) — konversi dan eksplorasi model warna RGB, CMYK, HSI, dan HSV.
5. [`morphology.py`](#5-morphologypy) — operasi morfologi erosi, dilasi, opening, dan closing, ditambah eksplorasi top-hat, black-hat, dan hit-or-miss.

---

# 1. `intro.py`

Program pengenalan operasi dasar citra berwarna menggunakan BGR channel pada OpenCV.
Program ini dapat membaca dan menampilkan gambar yang sudah terfilter.
Filter pada gambar adalah menukar nilai biru ke channel merah dan nilai merah ke channel biru.
Berikut adalah perbandingan gambar sebelum dan sesudah difilter.
![Hasil Filter](image/image_compare.jpg)

Selain menampilkan gambar, program juga dapat membaca webcam dan menampilkannya.
Webcam yang dibaca difilter per 50 frame, mulai dari filter warna biru, hijau, merah, dan filter tukar data warna.

---

# 2. `ti-eq.py`
Program ini berisi implementasi manual beberapa transformasi intensitas citra grayscale serta ekualisasi histogram. Bagian transformasi intensitas ditulis manual per piksel tanpa fungsi bawaan library.

### 2.1 Citra Negatif
Setiap nilai intensitas `r` dibalik terhadap rentang grayscale `0–255`.
Hasil gambar yang sudah dibalik:
![Citra negatif](image/citra_negatif.jpg)

### 2.2 Transformasi Log
Program menghitung transformasi menggunakan `math.log()` secara manual, kemudian membatasi hasil ke rentang `0–255` sebelum dikonversi kembali ke `uint8`.
Hasil gambar setelah transformasi:
![Citra log](image/citra_log.jpg)

### 2.3 Transformasi Gamma
Menggunakan nilai gamma di bawah `1` untuk membuat citra menjadi lebih terang.
Hasil gambar setelah transformasi:
![Citra gamma](image/citra_gamma.jpg)

### 2.4 Contrast Stretching
Program terlebih dahulu mencari nilai minimum dan maksimum intensitas secara manual, kemudian dengan rumus transformasi didapatkan gambar yang lebih contrast (melebar histogramnya-nilai terlalu tinggi/rendah semakin bergeser dan nilai tengah bergeser sedikit).
Hasil gambar setelah transformasi:
![Citra contrast stretching](image/citra_contrast.jpg)

### 2.5 Piecewise Linear Transformation
Program membuat beberapa titik. Titik-titik ini menentukan agar nilai intensitas dibagi menjadi tiga daerah.
Masing-masing daerah mempunyai persamaan linear sendiri.
Hasil gambar setelah transformasi:
![Citra piecewise](image/citra_piecewise.jpg)

### 2.6 Thresholding
Program menggunakan nilai threshold yang ditentukan untuk diterapkan pada aturan threshold. Nilai threshold menentukan titik mana gambar menjadi sepenuhnya gelap/terang.
Hasil gambar setelah transformasi:
![Citra threshold](image/citra_threshold.jpg)

### 2.7 Ekualisasi Histogram & CLAHE
Program menyusun fungsi ekualisasi manual lewat tahapan histogram, probabilitas, CDF, pemetaan intensitas, hingga lookup table, lalu membandingkannya dengan `cv2.equalizeHist` dan mencoba CLAHE per petak kecil agar derau tidak terlalu naik.

---

# 3. `filter-spasial.py`
Program ini memperkenalkan filter spasial melalui implementasi konvolusi yang ditulis secara eksplisit pada matriks contoh, lalu dilanjutkan penerapan berbagai filter pada citra grayscale.
Di dalamnya mencakup penghalusan (*box filter*, *Gaussian*, dan *median* untuk derau *salt and pepper*), penajaman (*Laplacian*, *unsharp masking*, dan *highboost*), serta gradien tepi (*Sobel*).

---

# 4. `model-warna.py`
Program ini membaca citra dan mengonversinya ke beberapa model warna untuk melihat perbedaan representasi kanal dan rentang nilainya.
Mencakup kanal RGB dan konversi ke grayscale (BT.601), perhitungan konversi ke CMYK, fungsi konversi RGB ke HSI (menghitung hue, saturation, dan intensity), serta HSV di OpenCV beserta contoh masking rentang warna tertentu.

---

# 5. `morphology.py`
Program ini menerapkan operasi morfologi pada citra biner dan grayscale menggunakan berbagai *structuring element* (kotak, salib, elips, dan garis mendatar).
Mencakup operasi dasar erosi dan dilasi, dilanjutkan opening dan closing, serta percobaan top-hat, black-hat, dan hit-or-miss untuk mencari pola tertentu.
