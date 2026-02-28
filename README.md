# Backend HommaTheFood 🍔

Backend API untuk aplikasi Food Review menggunakan Python FastAPI dan Supabase.

## 📋 Daftar Isi
- [Teknologi yang Digunakan](#teknologi-yang-digunakan)
- [Struktur Folder](#struktur-folder)
- [Persiapan Awal](#persiapan-awal)
- [Cara Setup dan Menjalankan Backend](#cara-setup-dan-menjalankan-backend)
- [API Documentation](#api-documentation)
- [Troubleshooting](#troubleshooting)

## 🛠️ Teknologi yang Digunakan

- **FastAPI** - Modern web framework untuk Python
- **Supabase** - Backend as a Service (Database PostgreSQL)
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

## 📁 Struktur Folder

```
Backend HoomaTheFoodie/
├── app/
│   ├── __init__.py          # Inisialisasi aplikasi
│   ├── main.py              # Entry point aplikasi
│   ├── config.py            # Konfigurasi aplikasi
│   ├── database.py          # Koneksi database Supabase
│   ├── models/              # Pydantic models/schemas
│   │   ├── __init__.py
│   │   ├── restaurant.py    # Model restaurant
│   │   └── review.py        # Model review
│   ├── routes/              # API endpoints
│   │   ├── __init__.py
│   │   ├── restaurants.py   # Restaurant routes
│   │   └── reviews.py       # Review routes
│   └── utils/               # Helper functions
│       ├── __init__.py
│       └── helpers.py
├── .env                     # Environment variables (jangan di-commit)
├── .env.example             # Template environment variables
├── .gitignore              # File yang diabaikan Git
├── requirements.txt         # Python dependencies
└── README.md               # Dokumentasi ini
```

## 🔧 Persiapan Awal

Sebelum memulai, pastikan kamu sudah install:

### 1. Install Python
- Download Python 3.8 atau yang lebih baru dari [python.org](https://www.python.org/downloads/)
- Saat instalasi di Windows, **CENTANG** opsi "Add Python to PATH"
- Verifikasi instalasi dengan membuka Command Prompt/Terminal:
```bash
python --version
```
Harus muncul versi Python (contoh: Python 3.11.0)

### 2. Install Git (opsional, untuk clone repository)
- Download dari [git-scm.com](https://git-scm.com/downloads)
- Install dengan setting default

### 3. Dapatkan Akses Supabase
- Buat akun di [supabase.com](https://supabase.com) (gratis)
- Buat project baru
- Simpan **Project URL** dan **API Key (anon public)**

## 🚀 Cara Setup dan Menjalankan Backend

### Langkah 1: Download/Clone Repository

**Jika pakai Git:**
```bash
git clone https://github.com/[username]/Backend-HommaTheFood.git
cd Backend-HommaTheFood
```

**Atau download manual:**
- Download ZIP dari GitHub
- Extract folder
- Buka folder tersebut di Command Prompt/Terminal

### Langkah 2: Buat Virtual Environment

Virtual environment berguna untuk mengisolasi dependencies project ini dari Python global.

```bash
python -m venv .venv
```

**Penjelasan:** Command ini membuat folder `.venv` yang berisi Python environment terpisah.

### Langkah 3: Aktifkan Virtual Environment

**Windows (Command Prompt):**
```bash
.venv\Scripts\activate
```

**Windows (PowerShell):**
```bash
.venv\Scripts\Activate.ps1
```

**Mac/Linux:**
```bash
source .venv/bin/activate
```

**✅ Berhasil jika muncul `(.venv)` di awal baris command.**

**Catatan:** Jika PowerShell memberi error "cannot be loaded because running scripts is disabled", jalankan:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Langkah 4: Install Dependencies

Install semua library yang dibutuhkan:

```bash
pip install -r requirements.txt
```

**Tunggu sampai selesai** (biasanya 1-2 menit). Kamu akan melihat download progress untuk:
- fastapi
- uvicorn
- supabase
- python-dotenv
- dan library lainnya

**Verifikasi instalasi:**
```bash
pip list
```
Harus muncul list library yang terinstall.

### Langkah 5: Konfigurasi Environment Variables

#### 5.1 Buat file `.env`

**Windows:**
```bash
copy .env.example .env
```

**Mac/Linux:**
```bash
cp .env.example .env
```

**Atau buat manual:**
- Buka folder project di File Explorer
- Buat file baru bernama `.env` (persis, tanpa ekstensi)
- **Tips Windows:** Buka Notepad, Save As, ketik `.env`, pilih "All Files" di dropdown

#### 5.2 Edit file `.env`

Buka file `.env` dengan text editor (Notepad, VS Code, dll) dan isi:

```env
SUPABASE_URL=https://xxxxxxxxxxxx.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.xxxxxxxxxxxx
```

**Cara dapatkan nilai tersebut:**
1. Login ke [supabase.com](https://supabase.com)
2. Pilih project kamu
3. Klik icon **Settings** (gear) di sidebar
4. Klik **API**
5. Copy:
   - **Project URL** → masukkan ke `SUPABASE_URL`
   - **Project API keys → anon public** → masukkan ke `SUPABASE_KEY`

**⚠️ PENTING:** Jangan share file `.env` atau commit ke Git!

### Langkah 6: Setup Database (Supabase)

#### 6.1 Buat Table `restaurants`

1. Buka Supabase Dashboard
2. Klik **Table Editor** di sidebar
3. Klik **New Table**
4. Nama: `restaurants`
5. Tambahkan kolom:

| Column Name | Type | Default | Extra |
|-------------|------|---------|-------|
| id | uuid | gen_random_uuid() | Primary Key |
| name | text | - | NOT NULL |
| address | text | - | - |
| cuisine_type | text | - | - |
| rating | numeric | 0 | - |
| image_url | text | - | - |
| created_at | timestamptz | now() | - |

#### 6.2 Buat Table `reviews`

Ulangi langkah di atas untuk table `reviews`:

| Column Name | Type | Default | Extra |
|-------------|------|---------|-------|
| id | uuid | gen_random_uuid() | Primary Key |
| restaurant_id | uuid | - | Foreign Key → restaurants.id |
| user_name | text | - | NOT NULL |
| rating | integer | - | Check (1-5) |
| comment | text | - | - |
| created_at | timestamptz | now() | - |

**Jangan lupa set Foreign Key:**
- Klik `restaurant_id` → Add Foreign Key
- Reference table: `restaurants`
- Reference column: `id`

### Langkah 7: Jalankan Server

Ada 2 cara menjalankan server:

**Cara 1 (Recommended):**
```bash
uvicorn app.main:app --reload
```

**Cara 2:**
```bash
python -m app.main
```

**Flag `--reload`** membuat server otomatis restart saat ada perubahan code (bagus untuk development).

### Langkah 8: Test Backend

Jika berhasil, akan muncul di terminal:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**Buka browser dan akses:**
- API: http://localhost:8000
- Dokumentasi interaktif: http://localhost:8000/docs
- API Documentation: http://localhost:8000/redoc

### Langkah 9: Test Endpoint

Di browser, buka: http://localhost:8000/docs

Kamu akan melihat **Swagger UI** dengan semua endpoint yang tersedia:

- `GET /api/restaurants` - Ambil semua restaurant
- `POST /api/restaurants` - Tambah restaurant baru
- `GET /api/restaurants/{id}` - Ambil detail restaurant
- `PUT /api/restaurants/{id}` - Update restaurant
- `DELETE /api/restaurants/{id}` - Hapus restaurant
- `GET /api/reviews` - Ambil semua review
- `POST /api/reviews` - Tambah review baru
- Dan lainnya...

**Cara test:**
1. Klik endpoint yang mau dicoba
2. Klik **"Try it out"**
3. Isi parameter yang dibutuhkan
4. Klik **"Execute"**
5. Lihat response

## 📚 API Documentation

Setelah server berjalan, akses dokumentasi interaktif di:
- **Swagger UI:** http://localhost:8000/docs (Recommended - bisa test langsung)
- **ReDoc:** http://localhost:8000/redoc (Dokumentasi lebih rapi)

## ❌ Troubleshooting

### Problem: `python: command not found`
**Solusi:** 
- Python belum terinstall atau belum di PATH
- Install Python dari python.org
- Pastikan centang "Add Python to PATH" saat install

### Problem: `pip: command not found`
**Solusi:**
```bash
python -m pip install --upgrade pip
```

### Problem: `cannot be loaded because running scripts is disabled`
**Solusi (PowerShell):**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Problem: `ModuleNotFoundError: No module named 'fastapi'`
**Solusi:**
- Virtual environment belum diaktifkan
- Atau belum install dependencies
```bash
# Aktifkan venv dulu
.venv\Scripts\activate

# Lalu install
pip install -r requirements.txt
```

### Problem: `404 Not Found` atau `Connection Error` saat hit API
**Solusi:**
- Cek `.env` sudah benar
- Cek Supabase project masih aktif
- Cek table sudah dibuat
- Cek internet connection

### Problem: Server berhenti sendiri atau error saat startup
**Solusi:**
- Cek port 8000 tidak dipakai aplikasi lain
- Atau jalankan di port lain:
```bash
uvicorn app.main:app --reload --port 8080
```

### Problem: Table not found di Supabase
**Solusi:**
- Pastikan table `restaurants` dan `reviews` sudah dibuat di Supabase
- Cek spelling table name (huruf kecil semua)
- Pastikan sudah pilih project yang benar

## 💡 Tips Development

### Jalankan di Background (Optional)
```bash
# Windows
start uvicorn app.main:app --reload

# Mac/Linux
uvicorn app.main:app --reload &
```

### Lihat Log Real-time
Log otomatis muncul di terminal saat server jalan. Perhatikan:
- `INFO` - informasi biasa
- `WARNING` - peringatan
- `ERROR` - ada error

### Stop Server
Tekan `CTRL + C` di terminal

### Deactivate Virtual Environment
```bash
deactivate
```

## 👥 Kontributor

Developed with ❤️ for Food Lovers

## 📝 License

This project is for educational purposes.

## API Endpoints

### Restaurants

- `GET /api/v1/restaurants` - Get all restaurants
- `GET /api/v1/restaurants/{id}` - Get restaurant by ID
- `POST /api/v1/restaurants` - Create new restaurant
- `PUT /api/v1/restaurants/{id}` - Update restaurant
- `DELETE /api/v1/restaurants/{id}` - Delete restaurant

### Reviews

- `GET /api/v1/reviews` - Get all reviews
- `GET /api/v1/reviews?restaurant_id={id}` - Get reviews by restaurant
- `GET /api/v1/reviews/{id}` - Get review by ID
- `POST /api/v1/reviews` - Create new review
- `PUT /api/v1/reviews/{id}` - Update review
- `DELETE /api/v1/reviews/{id}` - Delete review

## Cara Mendapatkan Supabase Credentials

1. Buka [supabase.com](https://supabase.com)
2. Login atau buat akun baru
3. Buka project Anda
4. Pergi ke **Settings** → **API**
5. Copy **Project URL** (masukkan ke `SUPABASE_URL`)
6. Copy **anon/public key** (masukkan ke `SUPABASE_KEY`)

## Development

### Format Code
```bash
pip install black
black app/
```

### Run Tests (optional)
```bash
pip install pytest
pytest
```

## Troubleshooting

### Error: Module not found
Pastikan virtual environment sudah diaktifkan dan dependencies sudah diinstall:
```bash
pip install -r requirements.txt
```

### Error: Supabase connection
Pastikan `.env` file sudah dikonfigurasi dengan benar dengan URL dan KEY yang valid.

## License

MIT License
