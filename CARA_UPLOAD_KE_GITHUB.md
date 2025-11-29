# 📤 PANDUAN UPLOAD PROJECT KE GITHUB

## ✅ Status Repository Saat Ini

Repository Anda sudah terhubung dengan GitHub:
- **Remote URL:** `https://github.com/alandarsz/tes-praktikal-magang.git`
- **Branch:** `main`
- **Status:** Sudah terhubung dan siap untuk push

---

## 🚀 CARA UPLOAD PROJECT KE GITHUB

### Opsi 1: Jika Ada Perubahan Baru yang Belum Di-commit

Jika Anda sudah membuat perubahan baru setelah commit terakhir, ikuti langkah berikut:

#### 1. Cek Status Repository
```bash
cd C:\xampp\htdocs\tes-praktikal-magang
git status
```

#### 2. Tambahkan Semua File yang Diubah
```bash
# Tambahkan semua file yang diubah
git add .

# Atau tambahkan file spesifik
git add frontend/
git add backend/
git add *.md
```

#### 3. Commit Perubahan
```bash
git commit -m "Update: Perbaikan kategorisasi menu dan tampilan gambar"
```

**Contoh pesan commit yang baik:**
- `"Update: Perbaikan kategorisasi menu dan tampilan gambar"`
- `"Fix: Menu grouping berdasarkan kategori"`
- `"Feature: Tambah filter kategori dan search"`
- `"Update: Finalisasi project untuk submission"`

#### 4. Push ke GitHub
```bash
git push origin main
```

Jika ini pertama kali push, gunakan:
```bash
git push -u origin main
```

---

### Opsi 2: Jika Repository Baru (Belum Terhubung)

Jika repository belum terhubung dengan GitHub, ikuti langkah berikut:

#### 1. Inisialisasi Git (jika belum)
```bash
cd C:\xampp\htdocs\tes-praktikal-magang
git init
```

#### 2. Tambahkan Remote Repository
```bash
git remote add origin https://github.com/alandarsz/tes-praktikal-magang.git
```

#### 3. Tambahkan Semua File
```bash
git add .
```

#### 4. Commit Pertama
```bash
git commit -m "Initial commit: Restaurant Management System - Tes Praktikal Magang"
```

#### 5. Set Branch ke Main
```bash
git branch -M main
```

#### 6. Push ke GitHub
```bash
git push -u origin main
```

---

## 📋 CHECKLIST SEBELUM UPLOAD

### ✅ Pastikan File Penting Sudah Ada:

1. **README.md** - Dokumentasi project
2. **.gitignore** - File yang diabaikan Git (sudah ada)
3. **requirements.txt** - Dependencies Python (sudah ada)
4. **package.json** - Dependencies Node.js (sudah ada)
5. **Documentation files:**
   - `ANALISIS_PROYEK.md`
   - `EVALUASI_100_PERSEN.md`
   - `CARA_JALANKAN.md`
   - `PERBAIKAN_100_PERSEN.md`

### ✅ Pastikan File Sensitif TIDAK Di-upload:

File berikut sudah ada di `.gitignore`:
- `.env` - Environment variables (JWT secret, database password)
- `venv/` - Virtual environment Python
- `node_modules/` - Dependencies Node.js
- `__pycache__/` - Python cache
- `frontend/dist/` - Build files

---

## 🔧 TROUBLESHOOTING

### Error: "fatal: remote origin already exists"

Jika remote sudah ada, gunakan:
```bash
git remote set-url origin https://github.com/alandarsz/tes-praktikal-magang.git
```

### Error: "Authentication failed"

Anda perlu login ke GitHub:
1. Gunakan **Personal Access Token** (bukan password)
2. Atau gunakan **GitHub Desktop**
3. Atau setup **SSH key**

**Cara membuat Personal Access Token:**
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token
3. Copy token dan gunakan sebagai password saat push

### Error: "Updates were rejected"

Jika ada perubahan di GitHub yang tidak ada di lokal:
```bash
# Pull dulu perubahan dari GitHub
git pull origin main --rebase

# Lalu push lagi
git push origin main
```

### Error: "Large files detected"

Jika ada file besar yang tidak boleh di-upload:
```bash
# Hapus file dari staging
git reset HEAD <nama-file>

# Tambahkan ke .gitignore
echo "<nama-file>" >> .gitignore

# Commit perubahan
git add .gitignore
git commit -m "Add large files to gitignore"
```

---

## 📝 STRUKTUR FOLDER YANG AKAN DI-UPLOAD

```
tes-praktikal-magang/
├── backend/
│   ├── routes/
│   │   ├── menu_routes.py
│   │   ├── order_routes.py
│   │   └── auth_routes.py
│   ├── app.py
│   ├── auth.py
│   ├── config.py
│   ├── database.py
│   ├── requirements.txt
│   └── .gitignore
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Login.vue
│   │   │   ├── MenuList.vue
│   │   │   ├── MenuForm.vue
│   │   │   └── OrderList.vue
│   │   ├── api/
│   │   ├── utils/
│   │   ├── App.vue
│   │   └── main.js
│   ├── package.json
│   └── vite.config.js
├── README.md
├── ANALISIS_PROYEK.md
├── EVALUASI_100_PERSEN.md
├── CARA_JALANKAN.md
└── .gitignore
```

---

## 🎯 LANGKAH CEPAT (Quick Start)

Jika repository sudah terhubung dan hanya perlu push perubahan terbaru:

```bash
# 1. Masuk ke folder project
cd C:\xampp\htdocs\tes-praktikal-magang

# 2. Cek status
git status

# 3. Tambahkan semua perubahan
git add .

# 4. Commit
git commit -m "Final: Project siap untuk submission - 100% complete"

# 5. Push ke GitHub
git push origin main
```

---

## ✅ VERIFIKASI SETELAH UPLOAD

Setelah push berhasil, verifikasi di GitHub:

1. Buka: `https://github.com/alandarsz/tes-praktikal-magang`
2. Pastikan semua file sudah ada:
   - ✅ Folder `backend/` dengan semua file Python
   - ✅ Folder `frontend/` dengan semua file Vue.js
   - ✅ File dokumentasi (README.md, dll)
3. Pastikan file sensitif TIDAK ada:
   - ❌ `.env` tidak boleh ada
   - ❌ `venv/` tidak boleh ada
   - ❌ `node_modules/` tidak boleh ada

---

## 📌 TIPS PENTING

1. **Jangan commit file `.env`** - Berisi password dan secret key
2. **Jangan commit `node_modules/`** - Terlalu besar, install via npm
3. **Jangan commit `venv/`** - Virtual environment, install via pip
4. **Gunakan commit message yang jelas** - Deskripsikan perubahan
5. **Push secara berkala** - Jangan tunggu sampai akhir

---

## 🎉 SELESAI!

Setelah push berhasil, project Anda akan tersedia di:
**https://github.com/alandarsz/tes-praktikal-magang**

Repository ini bisa langsung digunakan sebagai deliverable untuk tes praktikal magang!

---

**Catatan:** Jika ada masalah, pastikan:
- Git sudah terinstall (`git --version`)
- Sudah login ke GitHub
- Repository di GitHub sudah dibuat
- Branch menggunakan `main` (bukan `master`)

