# NusaFind

**NusaFind** adalah aplikasi berbasis web untuk mencari destinasi wisata di Indonesia berdasarkan kata kunci dalam deskripsi destinasi menggunakan algoritma **Naive String Matching**.

Aplikasi ini dikembangkan sebagai bagian dari proyek mata kuliah Analisis dan Kompleksitas Algoritma. Selain menampilkan hasil pencarian, NusaFind juga menyajikan statistik proses pencocokan untuk mengamati kinerja algoritma.

## Gambaran Umum

Informasi destinasi wisata dalam sebuah dataset dapat dicari berdasarkan berbagai karakteristik, seperti aktivitas, suasana, atau daya tarik wisata.

NusaFind memungkinkan pengguna menemukan destinasi berdasarkan kata atau frasa tertentu yang terdapat dalam deskripsinya. Setiap deskripsi diperiksa menggunakan algoritma Naive String Matching untuk menentukan apakah kata kunci ditemukan.

Hasil pencarian dilengkapi dengan informasi destinasi dan metrik pengukuran algoritma.

## Fitur

- **Pencarian Kata Kunci** - Mencari destinasi wisata berdasarkan kata atau frasa dalam deskripsi.
- **Informasi Destinasi** - Menampilkan nama destinasi dan kota asal.
- **Jumlah Kemunculan** - Menghitung banyaknya kemunculan kata kunci dalam deskripsi.
- **Perbandingan Karakter** - Menampilkan jumlah perbandingan karakter selama proses pencarian.
- **Waktu Eksekusi** - Mengukur waktu yang dibutuhkan algoritma untuk menyelesaikan pencarian.

## Algoritma

NusaFind menggunakan **Naive String Matching**, yaitu algoritma pencocokan pola yang membandingkan karakter kata kunci dengan karakter teks secara berurutan.

Dalam proses pencarian, algoritma melakukan langkah-langkah berikut:

1. Menggunakan deskripsi destinasi sebagai teks dan kata kunci pengguna sebagai pola pencarian.
2. Menempatkan pola pada posisi awal teks.
3. Membandingkan karakter pola dengan karakter teks dari kiri ke kanan.
4. Menggeser pola satu posisi ke kanan apabila ditemukan ketidakcocokan.
5. Menghitung setiap kemunculan pola hingga seluruh teks selesai diperiksa.

### Analisis Kompleksitas

Misalkan:

- \(n\) = panjang deskripsi destinasi.
- \(m\) = panjang kata kunci.

| Kasus | Kompleksitas Waktu |
|---|---|
| Terbaik | \(O(n-m+1)\) |
| Rata-rata | \(O(nm)\) |
| Terburuk | \(O(nm)\) |

Kasus terburuk terjadi ketika algoritma melakukan hampir \(m\) perbandingan karakter pada setiap kemungkinan posisi pencocokan.

Selain analisis teoritis, NusaFind mencatat jumlah perbandingan karakter dan waktu eksekusi untuk mengamati kinerja algoritma dalam proses pencarian.

## Dataset

NusaFind menggunakan dataset **Indonesia Tourism Destination** yang tersedia di Kaggle.

- **Nama Dataset:** Indonesia Tourism Destination
- **Sumber:** [Kaggle – Indonesia Tourism Destination](https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination)
- **Data yang digunakan:** Nama destinasi, kota, dan deskripsi destinasi wisata.

Dataset perlu diunduh terlebih dahulu dan ditempatkan pada direktori yang sesuai dengan konfigurasi aplikasi.

## Teknologi

| Teknologi | Penggunaan |
|---|---|
| Python | Implementasi algoritma dan logika aplikasi |
| Streamlit | Antarmuka aplikasi berbasis web |
| Pandas | Membaca dan mengolah dataset |

## Instalasi dan Menjalankan Aplikasi

### Persyaratan

Pastikan perangkat telah memiliki:

- Python
- pip
- Git

### Langkah Instalasi

**1. Clone repository**

```bash
git clone <repository-url>
cd NusaFind
```

**2. Buat virtual environment**

```bash
python -m venv venv
```

Aktifkan virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

**3. Instal dependency**

```bash
pip install streamlit pandas
```

**4. Siapkan dataset**

Unduh dataset dari Kaggle, kemudian letakkan file CSV pada direktori yang digunakan oleh aplikasi.

**5. Jalankan aplikasi**

```bash
streamlit run app.py
```

Setelah aplikasi berjalan, buka alamat lokal yang ditampilkan oleh Streamlit melalui browser.

## Cara Penggunaan

1. Buka aplikasi NusaFind melalui browser.
2. Masukkan kata kunci destinasi wisata pada kolom pencarian.
3. Klik tombol **Cari Destinasi**.
4. Tunggu hingga proses pencarian selesai.
5. Lihat daftar destinasi yang sesuai dengan kata kunci.
6. Amati statistik pencarian yang meliputi jumlah kemunculan, perbandingan karakter, dan waktu eksekusi.

## Anggota Kelompok

| Nama | NIM |
|---|---|
| Kayla Sabrina Rayghita | 103012500085 |
| Mirza Zulfadhli Amin | 103012500093 |
| Mutiara Putri Syifani | 103012530051 |

## Informasi Akademik

**Mata Kuliah:** Analisis dan Kompleksitas Algoritma

Proyek ini dikembangkan untuk mengimplementasikan algoritma Naive String Matching serta mengamati proses dan kinerja pencocokan pola pada dataset destinasi wisata Indonesia.

---

*Dikembangkan untuk keperluan akademik.*
