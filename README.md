# Employee Management — Odoo 14 Module

Modul custom Odoo 14 untuk mengelola data karyawan dengan fungsi CRUD lengkap.

Dibuat oleh **Hilman Zahrawa Budiarto** sebagai bagian dari technical test seleksi.

---

## Fitur

- **CRUD Karyawan** — tambah, lihat, edit, dan hapus data karyawan
- **Data Identitas Pribadi** — nama, jenis kelamin, tempat/tanggal lahir, alamat, telepon, foto profil, dan social media (LinkedIn, Instagram, Facebook)
- **Data Autentikasi** — role (Employee / Intern / Freelance), email, kata sandi, status aktif
- **Data Pekerjaan** — departemen, jabatan, posisi, level, tanggal masuk, gaji pokok, dan informasi rekening bank
- **Riwayat Pendidikan** — multi-entry: jenjang, perguruan tinggi, jurusan, status, tahun lulus
- **Dokumen & Arsip** — upload KTP, NPWP, dan dokumen lainnya
- **Search & Filter** — cari berdasarkan nama/NIK/email, filter role dan status aktif, group by departemen/role/level

---

## Struktur Modul

```
employee_management/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── employee.py              # Model utama hr.simple.employee
│   └── employee_education.py   # Model riwayat pendidikan (One2many)
├── views/
│   └── employee_views.xml      # Tree, Form, Search view + Menu
└── security/
    └── ir.model.access.csv     # Hak akses model
```

---

## Dependensi

- Odoo 14
- Module `base` (sudah tersedia default di semua instalasi Odoo)
