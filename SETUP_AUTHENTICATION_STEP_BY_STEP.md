# 🔐 SETUP AUTHENTICATION GITHUB - STEP BY STEP

## ✅ Status Konfigurasi Saat Ini

- ✅ **Git Username:** `alandarsz`
- ✅ **Git Email:** `alandarma308@gmail.com`
- ⚠️ **Authentication:** Belum di-setup

---

## 🚀 CARA CEPAT: Personal Access Token (Recommended)

### Langkah 1: Buat Personal Access Token

1. **Buka halaman GitHub Settings:**
   - Klik: https://github.com/settings/tokens
   - Atau: GitHub → Profile Picture → Settings → Developer settings → Personal access tokens → Tokens (classic)

2. **Generate New Token:**
   - Klik: **"Generate new token"** → **"Generate new token (classic)"**

3. **Isi Form:**
   - **Note:** `tes-praktikal-magang`
   - **Expiration:** Pilih sesuai kebutuhan (misalnya 90 days atau No expiration)
   - **Select scopes:** ✅ Centang **`repo`** (Full control of private repositories)
     - Ini akan otomatis mencentang semua sub-options

4. **Generate:**
   - Scroll ke bawah
   - Klik: **"Generate token"**

5. **COPY TOKEN:**
   - ⚠️ **PENTING:** Token hanya muncul sekali!
   - Copy token yang muncul (format: `ghp_xxxxxxxxxxxxxxxxxxxx`)

---

### Langkah 2: Setup Token di Git

**Opsi A: Langsung Push dengan Token**

```powershell
# Ganti <TOKEN_ANDA> dengan token yang sudah di-copy
git push https://<TOKEN_ANDA>@github.com/alandarsz/tes-praktikal-magang.git main
```

**Opsi B: Simpan Token di Remote URL (Permanen)**

```powershell
# Ganti <TOKEN_ANDA> dengan token yang sudah di-copy
git remote set-url origin https://<TOKEN_ANDA>@github.com/alandarsz/tes-praktikal-magang.git

# Push
git push origin main
```

**Opsi C: Gunakan Credential Manager (Paling Mudah)**

```powershell
# Push (akan minta username & password)
git push origin main

# Saat diminta:
# Username: alandarsz
# Password: <PASTE_TOKEN_DI_SINI> (bukan password GitHub!)
```

Windows akan menyimpan credential ini untuk push selanjutnya.

---

### Langkah 3: Test Push

```powershell
git push origin main
```

Jika berhasil, akan muncul:
```
Enumerating objects: X, done.
Counting objects: 100% (X/X), done.
Writing objects: 100% (X/X), done.
To https://github.com/alandarsz/tes-praktikal-magang.git
   xxxxx..xxxxx  main -> main
```

---

## 🔒 CARA ALTERNATIF: SSH Key (Lebih Aman)

### Langkah 1: Generate SSH Key

```powershell
# Generate SSH key
ssh-keygen -t ed25519 -C "alandarma308@gmail.com"

# Tekan Enter untuk semua pertanyaan:
# - File location: (default) - Tekan Enter
# - Passphrase: (kosongkan) - Tekan Enter
# - Confirm passphrase: (kosongkan) - Tekan Enter
```

### Langkah 2: Copy Public Key

```powershell
# Tampilkan public key
cat ~/.ssh/id_ed25519.pub

# Atau di Windows:
Get-Content ~/.ssh/id_ed25519.pub
```

**Copy seluruh output** (format: `ssh-ed25519 AAAA... email@example.com`)

### Langkah 3: Tambahkan ke GitHub

1. **Buka halaman SSH Keys:**
   - Klik: https://github.com/settings/keys
   - Atau: GitHub → Profile Picture → Settings → SSH and GPG keys

2. **Add New SSH Key:**
   - Klik: **"New SSH key"**
   - **Title:** `Tes Praktikal Magang`
   - **Key:** Paste public key yang sudah di-copy
   - Klik: **"Add SSH key"**

### Langkah 4: Test SSH Connection

```powershell
# Test connection
ssh -T git@github.com
```

Jika berhasil, akan muncul:
```
Hi alandarsz! You've successfully authenticated, but GitHub does not provide shell access.
```

### Langkah 5: Ubah Remote ke SSH

```powershell
# Ubah remote URL ke SSH
git remote set-url origin git@github.com:alandarsz/tes-praktikal-magang.git

# Verifikasi
git remote -v

# Push
git push origin main
```

---

## 🛠️ MENGGUNAKAN SCRIPT OTOMATIS

Saya sudah membuat script PowerShell untuk membantu setup:

```powershell
# Jalankan script
.\setup_github_auth.ps1
```

Script akan:
1. ✅ Cek konfigurasi Git
2. ✅ Bantu setup Personal Access Token
3. ✅ Bantu generate SSH Key (opsional)
4. ✅ Setup credential helper
5. ✅ Test connection

---

## ✅ VERIFIKASI SETELAH SETUP

### Cek Remote URL:
```powershell
git remote -v
```

**Untuk HTTPS dengan token:**
```
origin  https://ghp_xxxxx@github.com/alandarsz/tes-praktikal-magang.git (fetch)
origin  https://ghp_xxxxx@github.com/alandarsz/tes-praktikal-magang.git (push)
```

**Untuk SSH:**
```
origin  git@github.com:alandarsz/tes-praktikal-magang.git (fetch)
origin  git@github.com:alandarsz/tes-praktikal-magang.git (push)
```

### Test Push:
```powershell
git push origin main
```

---

## 🆘 TROUBLESHOOTING

### Error: "Permission denied (publickey)"

**Solusi:** Pastikan SSH key sudah ditambahkan ke GitHub dan remote URL menggunakan SSH.

### Error: "Authentication failed"

**Solusi:** 
- Pastikan token masih valid (belum expired)
- Pastikan token memiliki scope `repo`
- Coba buat token baru

### Error: "fatal: could not read Username"

**Solusi:**
```powershell
# Clear credential
git credential-manager-core erase

# Push lagi (akan minta username & password)
git push origin main
```

### Error: "remote: Support for password authentication was removed"

**Solusi:** GitHub tidak lagi menerima password. Harus menggunakan Personal Access Token atau SSH Key.

---

## 📝 REKOMENDASI

**Untuk pemula:** Gunakan **Personal Access Token** dengan **Credential Manager** (Opsi C) - paling mudah.

**Untuk jangka panjang:** Gunakan **SSH Key** - lebih aman dan tidak perlu input token setiap kali.

---

## ✅ SETELAH AUTHENTICATION BERHASIL

Setelah setup berhasil, push semua perubahan:

```powershell
# Cek status
git status

# Push ke GitHub
git push origin main
```

**Verifikasi di GitHub:**
- Buka: https://github.com/alandarsz/tes-praktikal-magang
- Pastikan semua file sudah ada

---

**Selamat! Project Anda sudah siap di-upload ke GitHub! 🎉**

