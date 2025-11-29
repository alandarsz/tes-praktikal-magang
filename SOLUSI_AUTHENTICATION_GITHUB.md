# 🔐 SOLUSI AUTHENTICATION GITHUB

## ⚠️ Masalah yang Terjadi

Push ke GitHub gagal karena masalah authentication:
```
remote: Permission to alandarsz/tes-praktikal-magang.git denied to armedifaiz.
fatal: unable to access 'https://github.com/alandarsz/tes-praktikal-magang.git/': The requested URL returned error: 403
```

**Penyebab:** Git menggunakan kredensial user `armedifaiz` yang tidak punya akses ke repository `alandarsz/tes-praktikal-magang`.

---

## ✅ SOLUSI 1: Gunakan Personal Access Token (Paling Mudah)

### Langkah-langkah:

1. **Buat Personal Access Token di GitHub:**
   - Buka: https://github.com/settings/tokens
   - Klik: **"Generate new token"** → **"Generate new token (classic)"**
   - Beri nama: `tes-praktikal-magang`
   - Pilih scope: ✅ **repo** (full control of private repositories)
   - Klik: **"Generate token"**
   - **COPY TOKEN** (hanya muncul sekali!)

2. **Gunakan Token saat Push:**
   ```bash
   # Push dengan token
   git push https://<TOKEN>@github.com/alandarsz/tes-praktikal-magang.git main
   ```
   
   Atau ubah remote URL:
   ```bash
   git remote set-url origin https://<TOKEN>@github.com/alandarsz/tes-praktikal-magang.git
   git push origin main
   ```

3. **Atau Simpan di Credential Manager (Windows):**
   - Saat push, Git akan minta username & password
   - Username: `alandarsz`
   - Password: **Paste token di sini** (bukan password GitHub!)

---

## ✅ SOLUSI 2: Setup SSH Key (Lebih Aman)

### Langkah-langkah:

1. **Generate SSH Key:**
   ```bash
   ssh-keygen -t ed25519 -C "your_email@example.com"
   # Tekan Enter untuk semua pertanyaan (default location, no passphrase)
   ```

2. **Copy Public Key:**
   ```bash
   cat ~/.ssh/id_ed25519.pub
   # Copy output-nya
   ```

3. **Tambahkan ke GitHub:**
   - Buka: https://github.com/settings/keys
   - Klik: **"New SSH key"**
   - Title: `Tes Praktikal Magang`
   - Key: Paste public key yang sudah di-copy
   - Klik: **"Add SSH key"**

4. **Ubah Remote URL ke SSH:**
   ```bash
   git remote set-url origin git@github.com:alandarsz/tes-praktikal-magang.git
   ```

5. **Test Connection:**
   ```bash
   ssh -T git@github.com
   # Harus muncul: "Hi alandarsz! You've successfully authenticated..."
   ```

6. **Push:**
   ```bash
   git push origin main
   ```

---

## ✅ SOLUSI 3: Gunakan GitHub Desktop (Paling Mudah untuk Pemula)

1. **Download GitHub Desktop:**
   - https://desktop.github.com/

2. **Login dengan akun GitHub Anda:**
   - File → Options → Accounts
   - Sign in dengan akun `alandarsz`

3. **Buka Repository:**
   - File → Add Local Repository
   - Pilih folder: `C:\xampp\htdocs\tes-praktikal-magang`

4. **Commit & Push:**
   - Tulis commit message
   - Klik "Commit to main"
   - Klik "Push origin"

---

## ✅ SOLUSI 4: Clear Credential dan Login Ulang

Jika ingin menggunakan HTTPS dengan login ulang:

```bash
# Clear credential yang tersimpan
git credential-manager-core erase
# Atau di Windows:
cmdkey /list
cmdkey /delete:git:https://github.com

# Push lagi (akan minta username & password)
git push origin main
# Username: alandarsz
# Password: Personal Access Token (bukan password GitHub!)
```

---

## 🎯 REKOMENDASI

**Untuk pemula:** Gunakan **SOLUSI 1 (Personal Access Token)** - paling mudah dan cepat.

**Untuk jangka panjang:** Gunakan **SOLUSI 2 (SSH Key)** - lebih aman dan tidak perlu input token setiap kali.

---

## 📝 SETELAH AUTHENTICATION BERHASIL

Setelah authentication berhasil, push perubahan:

```bash
# Cek status
git status

# Push ke GitHub
git push origin main
```

**Verifikasi di GitHub:**
- Buka: https://github.com/alandarsz/tes-praktikal-magang
- Pastikan semua file sudah ada

---

## ⚠️ PENTING: Jangan Commit File Sensitif

Pastikan file berikut **TIDAK** di-upload:
- ❌ `.env` (sudah ada di .gitignore)
- ❌ `venv/` (sudah ada di .gitignore)
- ❌ `node_modules/` (sudah ada di .gitignore)

---

## ✅ STATUS SAAT INI

✅ **Commit berhasil:** File `CARA_UPLOAD_KE_GITHUB.md` sudah di-commit
⏳ **Push pending:** Menunggu authentication

Setelah authentication berhasil, jalankan:
```bash
git push origin main
```

