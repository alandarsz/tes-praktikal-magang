# Backend - Restaurant Management API

Backend API untuk aplikasi manajemen restoran menggunakan Flask dan MySQL.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Buat file `.env` dari `.env.example` dan sesuaikan konfigurasi database:
```env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DATABASE=restaurant_db
JWT_SECRET_KEY=your-secret-key-change-in-production
```

**Catatan:** Untuk XAMPP, biasanya `MYSQL_PASSWORD` dikosongkan karena default MySQL tidak menggunakan password.

3. Pastikan MySQL di XAMPP sudah running dan database `restaurant_db` sudah dibuat di phpMyAdmin

4. Jalankan aplikasi:
```bash
python app.py
```

API akan berjalan di `http://localhost:5000`

## Default Admin Credentials
- Username: `admin`
- Password: `admin123`

