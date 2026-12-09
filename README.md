# Aplikasi Validasi Sampel Random Forest — Kecamatan Kuta Utara (2018 & 2026)

Aplikasi **Streamlit** standalone dan ringan untuk memverifikasi ulang, mengoreksi label, menghapus titik bermasalah, dan menambahkan titik sampel baru khusus **Kecamatan Kuta Utara, Kabupaten Badung, Bali**.

---

## 1. Status Validasi Sampel Terkini

Berdasarkan pembacaan langsung terhadap file GeoJSON (`data/training/kuta_utara_samples_2018.geojson` dan `data/training/kuta_utara_samples_2026.geojson`), **seluruh titik sampel tahun 2018 dan 2026 sudah selesai divalidasi 100% (`0` titik berstatus `Belum`)** dan siap untuk tahap verifikasi ulang (*double-check*) oleh rekan tim.

### Ringkasan Status Validasi

| Tahun | Total Titik | Valid | Dihapus | Belum Divalidasi | Sumber Sampel | Status |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **2018** | **286** | **265** | **21** | **0** | 281 Otomatis + 5 Manual | **Selesai (100%)** |
| **2026** | **280** | **251** | **29** | **0** | 280 Otomatis + 0 Manual | **Selesai (100%)** |
| **Total Gabungan** | **566** | **516** | **50** | **0** | 561 Otomatis + 5 Manual | **Selesai (100%)** |

### Rincian Sampel Valid per Kelas (5 Kelas Tutupan Lahan)

| Kode & Nama Kelas | Jumlah Valid 2018 | Jumlah Valid 2026 |
|---|:---:|:---:|
| `1. Sawah` | **97** | **69** |
| `2. Hutan / Kebun` | **44** | **38** |
| `3. Lahan Terbangun / Vila` | **76** | **102** |
| `4. Tanah Terbuka / Konstruksi` | **25** | **3** |
| `5. Semak / Rumput / Lahan Kering` | **23** | **39** |
| **Total Sampel Valid** | **265** | **251** |

---

## 2. Langkah-Langkah Menjalankan Aplikasi (Dari Download Repo sampai Jalan)

### Prasyarat
- **Python 3.10+** sudah terpasang (saat instalasi di Windows, pastikan mencentang **"Add Python to PATH"**).
- **Git** (opsional — jika memilih download via `git clone`).
- **Koneksi internet** untuk mengunduh dependensi saat pertama kali dijalankan dan memuat *tile* peta satelit resolusi tinggi (ESRI Wayback & EOX Sentinel-2 Cloudless).

### Langkah 1 — Download Repository ke Lokal

Pilih salah satu cara berikut:

- **Opsi A (via Git — Direkomendasikan):**
  ```bash
  git clone https://github.com/Order999/validasi-sampel-kuta-utara.git
  cd validasi-sampel-kuta-utara
  ```
- **Opsi B (Tanpa Git / Download ZIP):**
  1. Buka halaman repository GitHub di browser.
  2. Klik tombol **`<> Code`** → **`Download ZIP`**.
  3. Ekstrak file ZIP ke lokasi dengan path pendek (misalnya `D:\validasi` atau `C:\Projects\validasi`) agar terhindar dari batas panjang path Windows (`MAX_PATH`).

### Langkah 2 — Instalasi & Menjalankan Aplikasi

- **Opsi A (Otomatis 1-Klik di Windows — Direkomendasikan):**
  1. Buka folder hasil download/ekstrak.
  2. Klik dua kali file **`setup_and_run.bat`**.
  3. Skrip akan otomatis membuat virtual environment (`venv`), menginstal semua dependensi dari `requirements.txt` (hanya pada run pertama), lalu langsung menjalankan Streamlit.

- **Opsi B (Manual via Windows PowerShell / CMD):**
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  # Jika memakai CMD, gunakan: venv\Scripts\activate.bat
  pip install -r requirements.txt
  streamlit run app.py
  ```

- **Opsi C (Manual via macOS / Linux):**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  streamlit run app.py
  ```

### Langkah 3 — Membuka Aplikasi di Browser
Setelah server Streamlit berjalan, browser akan terbuka otomatis ke alamat:
- `http://localhost:8501`

Jika browser tidak terbuka otomatis, buka browser lalu salin alamat `http://localhost:8501` ke *address bar*.

---

## 3. Panduan Verifikasi Ulang & Menyimpan Hasil ke GitHub

1. **Pilih Tahun Sampel (`2018` / `2026`)** pada panel kiri (*sidebar*).
2. **Periksa Berurutan dengan `Next ➡️` / `⬅️ Prev`:**
   - Secara default opsi **"Lewati titik yang sudah Valid saat Next"** dimatikan (`False`), sehingga Anda dapat menelusuri ulang seluruh titik aktif satu per satu.
   - **Cincin Kuning (`🟡`)** menandai titik yang sedang diperiksa; **Hijau (`🟢`)** = Valid, **Oranye (`🟠`)** = Belum dicek.
3. **Jika Menemukan Titik yang Kurang Tepat:**
   - Klik tombol kelas yang benar (`1. Sawah`, `2. Hutan / Kebun`, `3. Lahan Terbangun / Vila`, `4. Tanah Terbuka / Konstruksi`, atau `5. Semak / Rumput / Lahan Kering`), atau
   - Klik **`🗑️ Hapus Titik Ini & Next ➡️`** untuk membuang titik tersebut.
   - Setiap perubahan langsung tersimpan otomatis ke file GeoJSON.
4. **Mengganti Basemap Bebas Awan (khusus 2018):**
   - Arsip ESRI `2018-12-14` memiliki tutupan awan di bagian barat laut Kuta Utara. Gunakan pilihan basemap default **`ESRI Wayback 2020-05-20 (Sub-Meter Bebas Awan)`**, **`EOX Sentinel-2 Cloudless 2018`**, atau **`ESRI Wayback 2017-01-11`** di dropdown sidebar.
5. **Menambahkan Titik Sampel Baru:**
   - Pindah ke mode **`➕ Tambah Titik Sampel Baru`**, klik lokasi di dalam batas kuning Kuta Utara pada peta, pilih kelasnya, lalu klik **`➕ Simpan Titik Baru`**.

### Menyimpan & Push Hasil Verifikasi Ulang ke GitHub

Semua perubahan langsung tertulis ke dua file GeoJSON berikut:
- `data/training/kuta_utara_samples_2018.geojson`
- `data/training/kuta_utara_samples_2026.geojson`

Setelah selesai memverifikasi ulang, *commit* dan *push* perubahan ke GitHub:
```bash
git add data/training/kuta_utara_samples_2018.geojson data/training/kuta_utara_samples_2026.geojson
git commit -m "Verifikasi ulang sampel training Kuta Utara 2018 & 2026"
git push
```

> Folder `venv/` sengaja diabaikan di `.gitignore` karena berisi binary spesifik OS/path lokal; `setup_and_run.bat` akan membuat `venv/` otomatis di setiap komputer.
