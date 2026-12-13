# Belajar DevOps — Code Quality Gate dengan Pylint & Branch Protection

Repo latihan untuk praktikum **P11**. Tujuannya: memaksa semua kode Python yang masuk ke branch `main` lolos ambang skor Pylint minimal **9/10** lewat GitHub Actions + Branch Protection (Rulesets).

## Prasyarat

- Git terpasang (`git --version`)
- Python 3.10+ (`python --version`)
- Akun GitHub
- Pylint lokal (opsional, untuk cek sebelum push):
  ```powershell
  python -m pip install pylint
  ```

## Struktur folder

```
belajar-devops-pylint/
├─ .github/
│  └─ workflows/
│     └─ pipeline-devops.yml     # pipeline GitHub Actions (Pylint)
├─ kalkulator.py                 # kode rapi  -> skor 10/10
├─ kode_bau_fixed.py             # hasil perbaikan kode_bau -> skor 10/10
├─ latihan/                      # DI-GITIGNORE, tidak ikut ke GitHub
│  ├─ kode_busuk.py              # kode buruk -> skor 6/10
│  └─ kode_bau.py                # kode buruk -> skor 0/10
├─ .gitignore
└─ README.md
```

> `latihan/` sengaja di-`.gitignore` supaya `main` selalu bersih dan pipeline tetap hijau. Saat mau menguji skenario gagal, salin file dari `latihan/` ke root pada branch uji (lihat langkah 6 & 8).

## Skor Pylint (hasil verifikasi lokal)

| File | Skor | Status `--fail-under=9` |
|---|---|---|
| `kalkulator.py` | 10.00 / 10 | LOLOS |
| `kode_bau_fixed.py` | 10.00 / 10 | LOLOS |
| `latihan/kode_busuk.py` | 6.00 / 10 | GAGAL |
| `latihan/kode_bau.py` | 0.00 / 10 | GAGAL |

Cek lokal:

```powershell
python -m pylint kalkulator.py kode_bau_fixed.py --score=y
```

---

## 1. Buat repo di GitHub

Buka github.com → **New repository**. Nama: `belajar-devops-pylint`, pilih **Public**, centang **Add a README file** (boleh juga tidak, karena repo ini sudah punya README), lalu **Create repository**.

## 2. Hubungkan folder ini ke repo

Jalankan di folder `belajar-devops-pylint` (Terminal VS Code):

```powershell
git init
git remote add origin https://github.com/<username>/belajar-devops-pylint.git
```

> Ganti `<username>` dengan username GitHub kamu.

## 3. Push kode bersih ke `main`

```powershell
git add .
git commit -m "tambah kode contoh, pipeline pylint, dan README"
git branch -M main
git push -u origin main
```

> Jika repo di GitHub sudah punya README, jalankan `git pull --rebase origin main` dulu sebelum push.

## 4. Cek pipeline

Buka repo di GitHub → tab **Actions** → klik workflow **Code Quality Gate (Pylint)** → job **Pylint quality check**.

Kode di `main` seharusnya **hijau** karena semua file yang ter-commit ber skor 10.

## 5. Memahami workflow

File: `.github/workflows/pipeline-devops.yml`

| Bagian | Isi | Penjelasan |
|---|---|---|
| Trigger push | `push: branches: ["**"]` | Jalan di semua branch, jadi skor bisa dicek sebelum bikin PR. |
| Trigger PR | `pull_request: branches: ["main"]` | Ini yang dijadikan **required status check** di branch protection. |
| Install Pylint | `pip install pylint` | Cukup lewat pip, tidak perlu container khusus. |
| Jalankan scan | `pylint **/*.py --fail-under=9` | `**/*.py` memindai semua file Python termasuk subfolder; `--fail-under=9` membuat job gagal bila skor < 9. |

### Apa itu YAML/YML?

YAML (*YAML Ain't Markup Language*) adalah format konfigurasi yang mengandalkan **indentasi spasi** (bukan `{}`, `[]`, atau `<>`). Dipakai luas untuk CI/CD (GitHub Actions), Docker Compose, dan Kubernetes. Gunakan **spasi, jangan TAB**, dan konsisten 2 spasi per level.

## 6. Uji skenario GAGAL (branch `percobaan-gagal`)

```powershell
git checkout -b percobaan-gagal
Copy-Item latihan\kode_busuk.py .
git add kode_busuk.py
git commit -m "percobaan kode kualitas rendah"
git push -u origin percobaan-gagal
```

Buka tab **Actions** → job **Pylint quality check** → langkah **Run Pylint with minimum score 9**. Skor `kode_busuk.py` = 6/10, jadi job **merah/gagal** dan kode **tetap masuk** ke branch tersebut (branch ini belum diproteksi).

## 7. Aktifkan Branch Protection (Rulesets)

GitHub → repo → **Settings** → bagian **Code and automation** → **Rulesets** (bukan *Branches*).

1. Klik **New ruleset** → **New branch ruleset**.
2. **Ruleset name**: `Proteksi Main`.
3. **Enforcement status**: **Active**.
4. **Target branches** → **Add target** → **Include default branch**.
5. Centang **Require a pull request before merging**
   - *Required approvals*: `0` (latihan sendiri).
6. Centang **Require status checks to pass before merging**.
   - **+ Add checks** → cari **`Pylint quality check`** → pilih.
7. Scroll ke bawah → **Create**.

> Setelah aktif, `git push origin main` langsung akan **ditolak**. Satu-satunya jalan masuk ke `main` adalah lewat Pull Request yang lolos Pylint.

## 8. Uji skenario GAGAL lewat PR (branch `fitur1`)

```powershell
git checkout main
git checkout -b fitur1
Copy-Item latihan\kode_bau.py .
git add kode_bau.py
git commit -m "percobaan kode kualitas rendah"
git push -u origin fitur1
```

Buka GitHub → **Compare & pull request** (`fitur1` → `main`). Di bagian bawah PR:

- Status check **Pylint quality check** tampil **merah (gagal)** — skor `kode_bau.py` = 0/10.
- Tombol **Merge pull request** otomatis **disabled** dengan keterangan status check belum lolos.

## 9. Uji skenario LOLOS

Perbaiki kodenya di branch yang sama:

```powershell
Remove-Item kode_bau.py
Copy-Item kode_bau_fixed.py kode_bau.py
git add -A
git commit -m "perbaiki kode sesuai PEP 8"
git push
```

Status check otomatis jalan ulang. Karena skor sudah 10/10, **Pylint quality check** jadi **hijau** dan tombol **Merge pull request** aktif kembali. Merge PR → kode masuk `main` dengan aman.

---

## Troubleshooting

| Masalah | Penyebab & solusi |
|---|---|
| Workflow tidak muncul di Actions | Cek lokasi file harus persis `.github/workflows/pipeline-devops.yml`. |
| Error `yaml` / workflow invalid | Indentasi salah. Pakai spasi (bukan TAB), 2 spasi per level. |
| `push origin main` ditolak | Branch protection aktif — memang begitu. Pakai PR. |
| Lokal: `pylint **/*.py` error di PowerShell | PowerShell tidak mendukung globstar. Pakai `python -m pylint . --recursive=y` atau sebut filenya. |
| Skor lokal beda dengan CI | Versi Pylint berbeda. Samakan dengan `python -m pip install --upgrade pylint`. |
| Job hijau tapi PR tetap ter-block | Nama check di Rulesets harus sama persis: `Pylint quality check`. |

## Membersihkan branch uji (opsional)

```powershell
git branch -d percobaan-gagal
git branch -d fitur1
git push origin --delete percobaan-gagal
git push origin --delete fitur1
```

Selamat mencoba!
