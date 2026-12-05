
# GitHub Profile Viewer

## Identitas Praktikan
- Nama: Zuleyka Aurelia Maharani
- NIM: 1520250125

## Deskripsi Program
GitHub Profile Viewer merupakan program Python yang menggunakan GitHub REST API untuk mengambil dan menampilkan informasi profil pengguna GitHub serta daftar repository publik milik pengguna tersebut.

Program ini menggunakan library requests untuk mengirim permintaan ke GitHub API dan mengolah respons JSON menjadi dictionary Python.

## Fitur Program
1. Mengambil data profil pengguna GitHub.
2. Menampilkan username dan nama pengguna.
3. Menampilkan jumlah repository publik.
4. Menampilkan jumlah followers dan following.
5. Menampilkan tanggal pembuatan akun.
6. Menampilkan 5 repository pertama beserta nama dan bahasa pemrogramannya.
7. Menampilkan pesan jika username tidak ditemukan.

## Teknologi yang Digunakan
- Python
- GitHub REST API
- Library Requests
- Git dan GitHub

## Cara Menjalankan Program

### 1. Membuat Virtual Environment
```bash
python -m venv venv
```

### 2. Mengaktifkan Virtual Environment di Windows
```bash
venv\Scripts\activate
```

### 3. Menginstal Library Requests
```bash
pip install requests
```

### 4. Menjalankan Program
```bash
python main.py
```

## Screenshot Hasil Program
Berikut merupakan hasil pengujian program GitHub Profile Viewer:
![Hasil Program](hasil_program.png)

## Riwayat Commit
Berikut adalah riwayat perubahan program yang telah dilakukan:
| No | Pesan Commit |
|---|---|
| 1 | Initial commit |
| 2 | Tambah fungsi ambil_user |
| 3 | Tambah fungsi ambil_repo |
| 4 | Tambah fungsi tampilkan_profil |
| 5 | Tambah program utama dan daftar repository |
| 6 | Tambah file gitignore |
| 7 | Lengkapi dokumentasi README |
| 8 | Menambahkan screenshot hasil program |
| 9 | Update README.md |
