# Standarisasi Coding — Tugas Pengujian & Integrasi

## 📋 Deskripsi
Project latihan penerapan standar pengujian (AAA, FIRST) dan integrasi kode
(GitHub Actions CI) pada modul `ShoppingCart` dan `User`.

## 🛠️ Teknologi
- Python 3.11
- pytest + pytest-cov (testing dan coverage)
- Ruff (linting)
- Black (formatting)
- GitHub Actions (CI)

## 🚀 Cara Menjalankan

```bash
python -m venv venv
source venv/bin/activate        # Windows PowerShell: venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest                                   # jalankan test
pytest --cov --cov-report=term-missing   # test + coverage
ruff check .                             # lint
black --check .                          # cek format
```

## 📊 Coverage
Coverage 100% (threshold CI: minimal 80%).

## 📁 Struktur
```text
src/            → source code (user.py, shopping_cart.py)
tests/          → unit test (25 test case)
.github/        → workflow CI
ANALISIS.md     → analisis kasus dan roadmap 3 bulan
```

## 👤 Author
- Nama: Permana Aji Bayu Laksono
- NIM: E41251170
- Kelas: D

## 📝 Catatan
- Semua test mengikuti struktur AAA (Arrange, Act, Assert)
- Penamaan test: `test_should_<perilaku>_when_<kondisi>`
- Coverage target: 80%+ (tercapai: 100%)
