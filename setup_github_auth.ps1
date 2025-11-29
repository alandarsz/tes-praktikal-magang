# Script Setup GitHub Authentication
# Jalankan dengan: .\setup_github_auth.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  SETUP GITHUB AUTHENTICATION" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Cek Git config
Write-Host "[1/5] Checking Git configuration..." -ForegroundColor Yellow
$gitName = git config --global user.name
$gitEmail = git config --global user.email
Write-Host "  Username: $gitName" -ForegroundColor Green
Write-Host "  Email: $gitEmail" -ForegroundColor Green
Write-Host ""

# Opsi 1: Personal Access Token
Write-Host "[2/5] OPTION 1: Personal Access Token (Recommended)" -ForegroundColor Yellow
Write-Host "  Step 1: Buka https://github.com/settings/tokens" -ForegroundColor White
Write-Host "  Step 2: Klik 'Generate new token' -> 'Generate new token (classic)'" -ForegroundColor White
Write-Host "  Step 3: Beri nama: 'tes-praktikal-magang'" -ForegroundColor White
Write-Host "  Step 4: Pilih scope: repo (full control)" -ForegroundColor White
Write-Host "  Step 5: Klik 'Generate token' dan COPY TOKEN" -ForegroundColor White
Write-Host ""
$token = Read-Host "  Masukkan Personal Access Token Anda (atau tekan Enter untuk skip)"
if ($token) {
    Write-Host "  Setting up token authentication..." -ForegroundColor Yellow
    git remote set-url origin "https://$token@github.com/alandarsz/tes-praktikal-magang.git"
    Write-Host "  ✅ Token authentication configured!" -ForegroundColor Green
    Write-Host ""
    Write-Host "  Testing connection..." -ForegroundColor Yellow
    git ls-remote origin > $null 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✅ Connection successful!" -ForegroundColor Green
    } else {
        Write-Host "  ⚠️  Connection test failed. Please check your token." -ForegroundColor Red
    }
} else {
    Write-Host "  ⏭️  Skipped token setup" -ForegroundColor Gray
}
Write-Host ""

# Opsi 2: SSH Key
Write-Host "[3/5] OPTION 2: SSH Key (More Secure)" -ForegroundColor Yellow
$useSSH = Read-Host "  Generate SSH key? (y/n)"
if ($useSSH -eq "y" -or $useSSH -eq "Y") {
    Write-Host "  Generating SSH key..." -ForegroundColor Yellow
    
    # Generate SSH key
    $sshKeyPath = "$env:USERPROFILE\.ssh\id_ed25519"
    if (-not (Test-Path $sshKeyPath)) {
        ssh-keygen -t ed25519 -C "$gitEmail" -f $sshKeyPath -N '""'
        Write-Host "  ✅ SSH key generated!" -ForegroundColor Green
    } else {
        Write-Host "  ℹ️  SSH key already exists" -ForegroundColor Gray
    }
    
    # Display public key
    Write-Host ""
    Write-Host "  📋 COPY PUBLIC KEY DI BAWAH INI:" -ForegroundColor Cyan
    Write-Host "  ========================================" -ForegroundColor Cyan
    Get-Content "$sshKeyPath.pub"
    Write-Host "  ========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "  Step 1: Buka https://github.com/settings/keys" -ForegroundColor White
    Write-Host "  Step 2: Klik 'New SSH key'" -ForegroundColor White
    Write-Host "  Step 3: Title: 'Tes Praktikal Magang'" -ForegroundColor White
    Write-Host "  Step 4: Paste public key di atas" -ForegroundColor White
    Write-Host "  Step 5: Klik 'Add SSH key'" -ForegroundColor White
    Write-Host ""
    
    $addSSH = Read-Host "  Sudah menambahkan SSH key ke GitHub? (y/n)"
    if ($addSSH -eq "y" -or $addSSH -eq "Y") {
        # Test SSH connection
        Write-Host "  Testing SSH connection..." -ForegroundColor Yellow
        $sshTest = ssh -T git@github.com 2>&1
        if ($sshTest -match "successfully authenticated") {
            Write-Host "  ✅ SSH connection successful!" -ForegroundColor Green
            
            # Change remote to SSH
            git remote set-url origin "git@github.com:alandarsz/tes-praktikal-magang.git"
            Write-Host "  ✅ Remote URL changed to SSH" -ForegroundColor Green
        } else {
            Write-Host "  ⚠️  SSH connection test failed" -ForegroundColor Red
            Write-Host "  Output: $sshTest" -ForegroundColor Gray
        }
    }
}
Write-Host ""

# Setup credential helper untuk Windows
Write-Host "[4/5] Setting up credential helper..." -ForegroundColor Yellow
git config --global credential.helper manager-core
Write-Host "  ✅ Credential helper configured!" -ForegroundColor Green
Write-Host ""

# Final test
Write-Host "[5/5] Final verification..." -ForegroundColor Yellow
Write-Host "  Remote URL:" -ForegroundColor White
git remote -v
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  SETUP COMPLETE!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Sekarang coba push dengan:" -ForegroundColor Yellow
Write-Host "  git push origin main" -ForegroundColor White
Write-Host ""

