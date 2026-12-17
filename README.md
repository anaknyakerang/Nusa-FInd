# NusaFind

Aplikasi web untuk mencari destinasi wisata Indonesia berdasarkan kata kunci pada deskripsinya, menggunakan algoritma **Naive String Matching** versi **iteratif** dan **rekursif**, lengkap dengan benchmark *running time* untuk membandingkan keduanya.

Proyek ini dibuat untuk tugas besar mata kuliah **Analisis Kompleksitas Algoritma** (Semester Ganjil 2026/2027), Program Studi S-1 Informatika, Telkom University.

## Daftar Isi

- [Fitur](#fitur)
- [Algoritma](#algoritma)
- [Dataset](#dataset)
- [Teknologi](#teknologi)
- [Struktur Proyek](#struktur-proyek)
- [Instalasi](#instalasi)
- [Menjalankan Aplikasi](#menjalankan-aplikasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Dokumentasi API](#dokumentasi-api)
- [Konfigurasi](#konfigurasi)
- [Anggota Kelompok](#anggota-kelompok)

## Fitur

- **Pencarian kata kunci**: mencari destinasi yang deskripsinya memuat kata atau frasa tertentu (tidak membedakan huruf besar dan kecil).
- **Pilihan algoritma**: iteratif, rekursif, atau keduanya sekaligus.
- **Input size dapat diatur**: jumlah destinasi yang diproses ditentukan pengguna.
- **Statistik pencarian**: jumlah destinasi ditemukan, jumlah kemunculan, jumlah perbandingan karakter, dan waktu eksekusi.
- **Benchmark *running time***: tabel dan grafik perbandingan waktu iteratif vs rekursif pada berbagai ukuran masukan.
- **Mode lokal**: jika backend tidak aktif, halaman tetap dapat dipakai dengan data sintetis hingga 10.000 destinasi.

## Algoritma

Naive String Matching mencoba setiap posisi penjajaran pola pada teks. Pada tiap posisi, karakter pola dibandingkan dengan teks dari kiri ke kanan, dan pencocokan dihentikan pada ketidakcocokan pertama.

Pada NusaFind, teks adalah kolom `Description` pada dataset dan pola adalah kata kunci pengguna. Keduanya diubah ke huruf kecil sebelum dicocokkan.

| Versi | Cara kerja |
|---|---|
| Iteratif | Dua perulangan bersarang: perulangan luar menelusuri posisi 0 sampai n − m, perulangan dalam membandingkan karakter pola. |
| Rekursif | `search_index` membagi rentang posisi menjadi dua (*divide and conquer*), lalu `match_chars` membandingkan karakter secara rekursif pada satu posisi. |

Misalkan `n` adalah panjang deskripsi dan `m` panjang kata kunci.

| Aspek | Iteratif | Rekursif |
|---|---|---|
| Waktu, kasus terbaik | Θ(n) | Θ(n) |
| Waktu, kasus terburuk | Θ(n·m) | Θ(n·m) |
| Waktu, teks bahasa alami | Mendekati linear terhadap n | Mendekati linear terhadap n |
| Ruang tambahan | O(1) | O(m + log n) |

Untuk seluruh dataset berisi N destinasi, waktu total adalah O(N · n̄ · m) dengan n̄ panjang deskripsi rata-rata. Kedua versi memiliki kelas kompleksitas yang sama. Versi rekursif menanggung biaya tambahan berupa pemanggilan fungsi dan tumpukan rekursi. Analisis lengkap ada pada laporan.

## Dataset

Aplikasi memakai dataset **Indonesia Tourism Destination** dari Kaggle.

- **Sumber:** [Indonesia Tourism Destination](https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination)
- **Berkas:** `tourism_with_id.csv`
- **Kolom yang dipakai:** `Place_Name`, `City`, `Category`, `Description`

Dataset tidak disertakan dalam repositori jika lisensinya melarang. Unduh dari Kaggle dan letakkan `tourism_with_id.csv` di direktori utama proyek, sejajar dengan `app.py`.

## Teknologi

| Teknologi | Kegunaan |
|---|---|
| Python 3 | Implementasi algoritma dan logika server |
| Flask | REST API dan penyajian halaman |
| Flask-CORS | Mengizinkan akses API dari origin lain |
| pandas | Membaca dan mengolah dataset |
| HTML, Tailwind CSS | Antarmuka web satu halaman |
| Chart.js | Grafik *running time* |

## Struktur Proyek

```
NusaFind/
├── app.py                  # Backend Flask: algoritma, endpoint, benchmark
├── frontend/
│   └── index.html          # Antarmuka web (Dashboard, Search, Analysis)
├── tourism_with_id.csv     # Dataset (unduh dari Kaggle)
├── requirements.txt        # Daftar dependensi Python
└── README.md
```

## Instalasi

### Prasyarat

- Python 3.9 atau lebih baru
- pip
- Git

### Langkah

1. Clone repositori.

   ```bash
   git clone <repository-url>
   cd NusaFind
   ```

2. Buat dan aktifkan virtual environment.

   ```bash
   python -m venv venv
   ```

   Windows:

   ```bash
   venv\Scripts\activate
   ```

   Linux atau macOS:

   ```bash
   source venv/bin/activate
   ```

3. Pasang dependensi.

   ```bash
   pip install -r requirements.txt
   ```

   Isi `requirements.txt`:

   ```
   flask
   flask-cors
   pandas
   ```

4. Unduh dataset dari Kaggle, lalu letakkan `tourism_with_id.csv` di direktori utama proyek.

## Menjalankan Aplikasi

```bash
python app.py
```

Server berjalan di `http://127.0.0.1:8084`. Buka alamat tersebut di browser. Pastikan halaman menampilkan status hijau "Terhubung ke backend Flask".

Jika `index.html` dibuka langsung dari berkas (`file://`) atau dari server lain seperti Live Server, halaman tetap mencoba terhubung ke `http://127.0.0.1:8084`. Hal ini hanya berhasil karena CORS diaktifkan pada `app.py`.

## Cara Penggunaan

1. Buka halaman **Search**.
2. Masukkan kata kunci, misalnya `pantai`.
3. Pilih algoritma (**Iterative**, **Recursive**, atau **Compare Both**) dan atur input size.
4. Klik **SEARCH**, lalu lihat daftar destinasi beserta jumlah kemunculan, perbandingan karakter, dan waktu eksekusi.
5. Buka halaman **Analysis**, pilih input size maksimum dan jumlah pengulangan, lalu klik **RUN BENCHMARK**.
6. Lihat tabel dan grafik perbandingan *running time* iteratif dan rekursif.

## Dokumentasi API

Semua respons berformat JSON. Nilai `algorithm` yang valid: `iteratif`, `rekursif`, `keduanya`.

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/health` | Memeriksa status server dan jumlah data |
| GET, POST | `/api/search` | Mencari destinasi berdasarkan kata kunci |
| GET, POST | `/api/benchmark` | Mengukur *running time* pada beberapa input size |

### `GET /api/search`

| Parameter | Wajib | Keterangan |
|---|---|---|
| `keyword` | Ya | Kata kunci pencarian |
| `algorithm` | Tidak | Default `iteratif` |
| `size` | Tidak | Jumlah destinasi yang diproses, 1 sampai jumlah data (default 50) |

```bash
curl "http://127.0.0.1:8084/api/search?keyword=pantai&algorithm=keduanya&size=100"
```

Contoh bentuk respons (nilai hanya ilustrasi):

```json
{
  "keyword": "pantai",
  "algorithm": "keduanya",
  "input_size": 100,
  "jumlah_ditemukan": 12,
  "perbandingan_karakter": 15000,
  "waktu_eksekusi_ms": 1.2345,
  "hasil": [
    {
      "nama_destinasi": "Nama Destinasi",
      "kota": "Nama Kota",
      "kategori": "Bahari",
      "jumlah_kemunculan": 2
    }
  ],
  "perbandingan_algoritma": {
    "iteratif": { "perbandingan_karakter": 15000, "waktu_eksekusi_ms": 1.2345, "jumlah_ditemukan": 12 },
    "rekursif": { "perbandingan_karakter": 15000, "waktu_eksekusi_ms": 2.3456, "jumlah_ditemukan": 12 }
  }
}
```

### `GET /api/benchmark`

| Parameter | Wajib | Keterangan |
|---|---|---|
| `keyword` | Ya | Kata kunci pengujian |
| `algorithm` | Tidak | Default `iteratif`; gunakan `keduanya` untuk membandingkan |
| `size` | Tidak | Input size maksimum |
| `repetitions` | Tidak | Jumlah pengulangan per titik, 1 sampai 20 (default 3). Hasil dirata-ratakan. |

```bash
curl "http://127.0.0.1:8084/api/benchmark?keyword=pantai&algorithm=keduanya&size=200&repetitions=3"
```

Respons berisi daftar `hasil` dengan field `input_size`, `iteratif_ms`, dan `rekursif_ms` untuk setiap ukuran masukan.

### Kode kesalahan

| Status | Penyebab |
|---|---|
| 400 | Parameter tidak valid atau kosong (pesan pada field `error`) |
| 404 | Endpoint tidak ditemukan |
| 405 | Method tidak diizinkan |

## Konfigurasi

Konfigurasi diatur lewat *environment variable* (semuanya opsional).

| Variabel | Default | Keterangan |
|---|---|---|
| `DATASET_PATH` | `tourism_with_id.csv` | Lokasi berkas dataset |
| `HOST` | `127.0.0.1` | Alamat server |
| `PORT` | `8084` | Port server |

Contoh (Windows PowerShell):

```powershell
$env:PORT = "9000"; python app.py
```

## Anggota Kelompok

| Nama | NIM |
|---|---|
| Kayla Sabrina Rayghita | 103012500085 |
| Mirza Zulfadhli Amin | 103012500093 |
| Mutiara Putri Syifani | 103012530051 |

## Informasi Akademik

Mata Kuliah: Analisis Kompleksitas Algoritma
Program Studi S-1 Informatika, Fakultas Informatika, Telkom University, Bandung, 2026.

Proyek ini dikembangkan untuk keperluan akademik.
