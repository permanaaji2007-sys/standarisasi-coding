# Analisis Kasus: Tim dengan 15 Developer

**Nama:** Permana Aji Bayu Laksono | **NIM:** E41251170 | **Kelas:** D

## 1. Identifikasi Masalah

Berdasarkan skenario:
- 15 developer, semua commit langsung ke `main`
- Tidak ada CI/CD
- Test coverage 25%
- Bug production setiap minggu

### Masalah Utama

| # | Masalah | Dampak |
|---|---------|--------|
| 1 | Tidak ada branch strategy | Konflik merge sering terjadi dan `main` mudah rusak |
| 2 | Tidak ada code review | Kode berkualitas rendah dan celah keamanan lolos ke `main` |
| 3 | Tidak ada CI/CD | Bug tidak terdeteksi sebelum sampai ke production |
| 4 | Coverage 25% | Regresi (fitur lama rusak oleh perubahan baru) tidak terdeteksi |
| 5 | Tidak ada quality gate | Tidak ada standar minimum yang harus dipenuhi sebelum merge |

### Akar Masalah

**Kurangnya standarisasi proses integrasi kode.** Semua developer bekerja tanpa
kontrak yang jelas tentang bagaimana kode digabungkan, diperiksa, dan diuji. Lima masalah di atas
adalah gejala dari satu penyebab ini.

## 2. Standar yang Harus Diterapkan Pertama

**Prioritas 1 (Minggu 1-2): Branch protection + code review**
- Alasan: menghentikan kerusakan baru ("stop the bleeding"). Tanpa ini, `main` tetap bisa rusak
  kapan saja sehingga perbaikan lain sia-sia.
- Aksi: aktifkan branch protection di `main` dan wajibkan minimal 1 reviewer.

**Prioritas 2 (Minggu 3-4): CI sederhana**
- Alasan: kerusakan build dan test terdeteksi dalam hitungan menit, bukan setelah masuk production.
- Aksi: GitHub Actions minimal, yaitu lint dan test, dijadikan *required status check*.

**Prioritas 3 (Minggu 5-8): Naikkan coverage bertahap**
- Alasan: lompatan dari 25% ke 80% sekaligus tidak realistis dan memicu test asal-asalan.
- Aksi: target naik sekitar 10 poin setiap 2 minggu, dimulai dari modul paling kritis.

**Prioritas 4 (Minggu 9-12): Quality gate dan CD**
- Alasan: setelah budaya review dan test terbentuk, gate otomatis tidak lagi ditolak tim.
- Aksi: coverage threshold di CI dan deploy otomatis ke staging.

## 3. Roadmap 3 Bulan

### Bulan 1: Fondasi
- [ ] Aktifkan branch protection di `main`
- [ ] Terapkan conventional commits
- [ ] Wajib PR + 1 reviewer
- [ ] Setup CI dasar (lint + test)
- [ ] Sosialisasi standar ke seluruh tim

### Bulan 2: Peningkatan
- [ ] Coverage naik ke 50%
- [ ] Wajib unit test untuk setiap fitur baru
- [ ] Setup coverage reporting (Codecov)
- [ ] Mulai memakai checklist code review
- [ ] Refactor 5 modul paling kritis disertai test

### Bulan 3: Otomasi Penuh
- [ ] Coverage naik ke 70%
- [ ] Quality gate aktif (CI gagal jika coverage turun)
- [ ] CD ke staging otomatis
- [ ] Dokumentasi standar lengkap
- [ ] Retrospective dan pengukuran bug production

## 4. Metrik Keberhasilan

| Metrik | Baseline | Target 3 Bulan |
|--------|----------|----------------|
| Test coverage | 25% | >= 70% |
| Bug production per minggu | ~5 | <= 1 |
| Waktu merge PR | belum diukur | < 1 hari |
| `main` rusak per bulan | belum diukur | 0 |
| Waktu code review | belum diukur | < 4 jam |

Metrik yang belum punya baseline diukur dulu pada Bulan 1 agar peningkatannya bisa dibuktikan.
