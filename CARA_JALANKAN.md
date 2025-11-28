# 🚀 CARA MENJALANKAN WEBSITE DENGAN MUDAH

Panduan lengkap untuk menjalankan aplikasi Restaurant Management System.

---

## 📋 PRASYARAT

Pastikan sudah terinstall:
- ✅ **Python 3.8+** - [Download](https://www.python.org/downloads/)
- ✅ **Node.js 16+ dan npm** - [Download](https://nodejs.org/)
- ✅ **XAMPP dengan MySQL** - [Download](https://www.apachefriends.org/)

---

## 🎯 CARA CEPAT (Menggunakan Script)

### Windows (PowerShell/Batch)

**Cara Paling Mudah:**
1. **Double-click `jalankan-semua.bat`**
   - Script ini akan otomatis:
     - Setup dan menjalankan Backend (Python/Flask)
     - Setup dan menjalankan Frontend (Vue.js)
     - Membuka 2 terminal terpisah untuk masing-masing server

2. **Akses Website:**
   - Buka browser: `http://localhost:3000`
   - Login dengan:
     - Username: `admin`
     - Password: `admin123`

**Catatan:** Pastikan MySQL di XAMPP sudah running sebelum menjalankan script!

---

## 📝 CARA LENGKAP (Step-by-Step)

### STEP 1: Setup Database MySQL

1. **Buka XAMPP Control Panel**
2. **Start MySQL service** (klik tombol Start)
3. **Buka phpMyAdmin:**
   - Buka browser: `http://localhost/phpmyadmin`
4. **Buat Database:**
   - Klik "New" di sidebar kiri
   - Nama database: `restaurant_db`
   - Klik "Create"
   - **Atau** jalankan SQL:
     ```sql
     CREATE DATABASE restaurant_db;
     ```

**Catatan:** Database akan dibuat otomatis saat pertama kali menjalankan backend, tapi lebih baik dibuat manual dulu.

---

### STEP 2: Setup Backend (Python/Flask)

1. **Buka Terminal/PowerShell**
2. **Masuk ke folder backend:**
   ```bash
   cd C:\xampp\htdocs\tes-praktikal-magang\backend
   ```

3. **Install Dependencies (jika belum):**
   ```bash
   pip install -r requirements.txt
   ```

4. **Buat file `.env` (jika belum ada):**
   - Buat file baru dengan nama `.env` di folder `backend`
   - Isi dengan:
     ```env
     MYSQL_HOST=localhost
     MYSQL_USER=root
     MYSQL_PASSWORD=
     MYSQL_DATABASE=restaurant_db
     JWT_SECRET_KEY=your-secret-key-change-in-production
     ```
   - **Catatan:** XAMPP default biasanya tidak pakai password, jadi `MYSQL_PASSWORD` dikosongkan

5. **Jalankan Backend:**
   ```bash
   python app.py
   ```
   
   **Output yang benar:**
   ```
   Database initialized successfully!
   * Running on http://0.0.0.0:5000
   ```

6. **Biarkan terminal ini terbuka** (backend harus tetap running)

---

### STEP 3: Setup Frontend (Vue.js)

1. **Buka Terminal/PowerShell BARU** (jangan tutup yang backend)
2. **Masuk ke folder frontend:**
   ```bash
   cd C:\xampp\htdocs\tes-praktikal-magang\frontend
   ```

3. **Install Dependencies (jika belum):**
   ```bash
   npm install
   ```

4. **Jalankan Frontend:**
   ```bash
   npm run dev
   ```
   
   **Output yang benar:**
   ```
   VITE v5.x.x  ready in xxx ms
   
   ➜  Local:   http://localhost:3000/
   ➜  Network: use --host to expose
   ```

5. **Biarkan terminal ini juga terbuka** (frontend harus tetap running)

---

### STEP 4: Akses Website

1. **Buka Browser** (Chrome, Firefox, Edge, dll)
2. **Akses:** `http://localhost:3000`
3. **Login dengan:**
   - Username: `admin`
   - Password: `admin123`

---

## 🎮 MENGGUNAKAN APLIKASI

### Login
- Username: `admin`
- Password: `admin123`

### Menu Management
- Klik "Menu Management" untuk melihat daftar menu
- Klik "+ Add Menu" untuk menambah menu baru
- Upload gambar: pilih file atau masukkan URL
- Gunakan search box untuk mencari menu
- Gunakan dropdown "All Categories" untuk filter kategori
- Klik "Edit" untuk mengubah menu
- Klik "Delete" untuk menghapus menu

### Order Management
- Klik "Orders" untuk melihat daftar pesanan
- Klik "+ Add Order" untuk membuat pesanan baru
- Gunakan filter dropdown untuk filter berdasarkan status
- Klik "Mark Complete" untuk mengubah status pesanan
- Klik "Delete" untuk menghapus pesanan

---

## ⚠️ TROUBLESHOOTING

### Error: "Database connection error"

**Solusi:**
1. Pastikan MySQL di XAMPP sudah running
2. Cek file `.env` di folder `backend`
3. Pastikan database `restaurant_db` sudah dibuat
4. Cek username dan password MySQL di `.env`

### Error: "Module not found" (Python)

**Solusi:**
```bash
cd backend
pip install -r requirements.txt
```

### Error: "Cannot find module" (Node.js)

**Solusi:**
```bash
cd frontend
npm install
```

### Error: "Port 5000 already in use" (Backend)

**Solusi:**
- Tutup aplikasi lain yang menggunakan port 5000
- Atau ubah port di `backend/app.py`:
  ```python
  app.run(debug=True, host='0.0.0.0', port=5001)  # Ganti ke port lain
  ```

### Error: "Port 3000 already in use" (Frontend)

**Solusi:**
- Tutup aplikasi lain yang menggunakan port 3000
- Atau ubah port di `frontend/vite.config.js`

### CORS Error

**Solusi:**
- Pastikan backend berjalan di port 5000
- Pastikan frontend menggunakan proxy yang benar di `vite.config.js`
- Restart kedua server (backend dan frontend)

### Image tidak muncul setelah upload

**Solusi:**
- Pastikan folder `backend/uploads/` sudah dibuat
- Cek permission folder
- Pastikan backend masih running

---

## 🔄 RESTART APLIKASI

Jika perlu restart:

1. **Stop Server:**
   - Di terminal backend, tekan `Ctrl + C`
   - Di terminal frontend, tekan `Ctrl + C`
   - Tutup kedua terminal

2. **Jalankan ulang:**
   - Double-click `jalankan-semua.bat` lagi

---

## 📱 PORT YANG DIGUNAKAN

- **Backend:** `http://localhost:5000`
- **Frontend:** `http://localhost:3000`
- **MySQL:** `localhost:3306` (default XAMPP)

---

## ✅ CHECKLIST SEBELUM JALANKAN

- [ ] MySQL di XAMPP sudah running
- [ ] Database `restaurant_db` sudah dibuat
- [ ] File `.env` sudah dibuat di folder `backend`
- [ ] Dependencies Python sudah diinstall (`pip install -r requirements.txt`)
- [ ] Dependencies Node.js sudah diinstall (`npm install`)
- [ ] Port 5000 dan 3000 tidak digunakan aplikasi lain

---

## 🎉 SELESAI!

Jika semua langkah diikuti dengan benar, website akan berjalan di:
**http://localhost:3000**

Login dengan:
- Username: `admin`
- Password: `admin123`

**Selamat menggunakan aplikasi!** 🚀

---

**Butuh bantuan?** Cek bagian Troubleshooting di atas atau lihat file `README.md` untuk informasi lebih lengkap.

