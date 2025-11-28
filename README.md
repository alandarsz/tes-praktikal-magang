# Website Restoran - Tes Praktikal Magang IT Developer

Aplikasi web sederhana untuk manajemen restoran dengan fitur CRUD menu dan pesanan, dibangun menggunakan Python (Flask) untuk backend dan Vue.js untuk frontend.

## Fitur

### 1. Manajemen Menu Restoran
- ✅ Tambah menu (nama, deskripsi, harga, kategori, gambar opsional)
- ✅ Lihat daftar menu (dengan pagination dan search)
- ✅ Edit menu (ubah harga, nama, dll)
- ✅ Hapus menu

### 2. Manajemen Pesanan
- ✅ Tambah pesanan (pilih menu, jumlah, nama customer)
- ✅ Lihat daftar pesanan (status: pending, selesai)
- ✅ Update status pesanan
- ✅ Hapus pesanan

### 3. Autentikasi
- ✅ Login admin sederhana (username & password dari DB)

### Bonus Features
- ✅ Validasi form di frontend (harga tidak boleh negatif, dll)
- ✅ Notifikasi sukses/gagal menggunakan toast notification
- ✅ UI modern dengan Tailwind CSS
- ✅ Search dan filter untuk menu dan pesanan

## Teknologi yang Digunakan

### Backend
- Python 3.x
- Flask (Web Framework)
- MySQL (Database)
- Flask-CORS (Cross-Origin Resource Sharing)
- mysql-connector-python (MySQL Driver)

### Frontend
- Vue.js 3
- Vue Router (Routing)
- Axios (HTTP Client)
- Tailwind CSS (Styling)
- Vite (Build Tool)

## Prerequisites

Sebelum memulai, pastikan Anda telah menginstall:

1. **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
2. **Node.js 16+ dan npm** - [Download Node.js](https://nodejs.org/)
3. **XAMPP dengan MySQL** - [Download XAMPP](https://www.apachefriends.org/)

## Setup Instruksi

### 1. Pastikan XAMPP MySQL Berjalan

1. Buka XAMPP Control Panel
2. Start MySQL service
3. Buka phpMyAdmin di browser: `http://localhost/phpmyadmin`
4. Buat database baru dengan nama `restaurant_db`:
   ```sql
   CREATE DATABASE restaurant_db;
   ```

### 2. Setup Backend

1. Masuk ke folder backend:
```bash
cd C:\xampp\htdocs\tes-praktikal-magang\backend
```

2. Buat virtual environment (opsional tapi direkomendasikan):
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Buat file `.env` dari `.env.example`:
```bash
copy .env.example .env
```

5. Edit file `.env` dan sesuaikan konfigurasi database (untuk XAMPP default):
```env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DATABASE=restaurant_db
JWT_SECRET_KEY=your-secret-key-change-in-production
```

**Catatan:** XAMPP MySQL default biasanya tidak menggunakan password, jadi `MYSQL_PASSWORD` bisa dikosongkan.

6. Jalankan aplikasi backend:
```bash
python app.py
```

Backend akan berjalan di `http://localhost:5000`

**Catatan:** Database akan otomatis diinisialisasi saat pertama kali menjalankan aplikasi. User admin default akan dibuat:
- Username: `admin`
- Password: `admin123`

### 3. Setup Frontend

1. Buka terminal baru dan masuk ke folder frontend:
```bash
cd C:\xampp\htdocs\tes-praktikal-magang\frontend
```

2. Install dependencies:
```bash
npm install
```

3. Jalankan development server:
```bash
npm run dev
```

Frontend akan berjalan di `http://localhost:3000`

## Struktur Database

### Tabel `users`
- `id` (INT, PRIMARY KEY, AUTO_INCREMENT)
- `username` (VARCHAR(50), UNIQUE)
- `password` (VARCHAR(255), HASHED)
- `created_at` (TIMESTAMP)

### Tabel `menu`
- `id` (INT, PRIMARY KEY, AUTO_INCREMENT)
- `nama` (VARCHAR(100))
- `deskripsi` (TEXT)
- `harga` (DECIMAL(10, 2))
- `kategori` (VARCHAR(50))
- `gambar` (VARCHAR(255), OPTIONAL)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

### Tabel `orders`
- `id` (INT, PRIMARY KEY, AUTO_INCREMENT)
- `customer_name` (VARCHAR(100))
- `menu_id` (INT, FOREIGN KEY)
- `quantity` (INT)
- `total_price` (DECIMAL(10, 2))
- `status` (ENUM: 'pending', 'selesai')
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

## API Endpoints

### Authentication
- `POST /api/auth/login` - Login admin

### Menu
- `GET /api/menu` - Get all menu (with search & pagination)
- `GET /api/menu/:id` - Get single menu
- `POST /api/menu` - Create menu (requires auth)
- `PUT /api/menu/:id` - Update menu (requires auth)
- `DELETE /api/menu/:id` - Delete menu (requires auth)

### Orders
- `GET /api/orders` - Get all orders (requires auth, with status filter & pagination)
- `GET /api/orders/:id` - Get single order (requires auth)
- `POST /api/orders` - Create order
- `PUT /api/orders/:id` - Update order status (requires auth)
- `DELETE /api/orders/:id` - Delete order (requires auth)

## Cara Menggunakan

1. **Login**
   - Buka browser dan akses `http://localhost:3000`
   - Login dengan credentials:
     - Username: `admin`
     - Password: `admin123`

2. **Manajemen Menu**
   - Klik "Menu Management" untuk melihat daftar menu
   - Klik "+ Add Menu" untuk menambah menu baru
   - Klik "Edit" untuk mengubah menu
   - Klik "Delete" untuk menghapus menu
   - Gunakan search box untuk mencari menu

3. **Manajemen Pesanan**
   - Klik "Orders" untuk melihat daftar pesanan
   - Klik "+ Add Order" untuk membuat pesanan baru
   - Gunakan filter untuk melihat pesanan berdasarkan status
   - Klik "Mark Complete" untuk mengubah status pesanan menjadi selesai
   - Klik "Delete" untuk menghapus pesanan

## Build untuk Production

### Backend
Backend sudah siap untuk production. Pastikan untuk:
- Mengubah `JWT_SECRET_KEY` di file `.env`
- Menonaktifkan debug mode di `app.py` (ubah `debug=True` menjadi `debug=False`)
- Menggunakan production-ready web server seperti Gunicorn

### Frontend
```bash
cd frontend
npm run build
```

File hasil build akan berada di folder `frontend/dist`

## Troubleshooting

### Error: Database connection failed
- Pastikan MySQL service di XAMPP sudah running
- Periksa konfigurasi di file `.env`
- Pastikan database `restaurant_db` sudah dibuat di phpMyAdmin
- Untuk XAMPP, biasanya tidak perlu password (kosongkan `MYSQL_PASSWORD`)

### Error: Module not found
- Pastikan semua dependencies sudah diinstall
- Untuk backend: `pip install -r requirements.txt`
- Untuk frontend: `npm install`

### CORS Error
- Pastikan backend berjalan di port 5000
- Pastikan frontend menggunakan proxy yang benar di `vite.config.js`

## Developer

Dibuat untuk Tes Praktikal Magang IT Developer

## License

MIT License

