# -*- coding: utf-8 -*-
from odoo import models, fields, api


class EmployeeManagement(models.Model):
    _name = 'hr.simple.employee'
    _description = 'Data Karyawan'

    # Identitas Pribadi
    name = fields.Char(string='Nama Lengkap', required=True)
    gender = fields.Selection([
        ('male', 'Laki-laki'),
        ('female', 'Perempuan'),
    ], string='Jenis Kelamin', default='male')
    birth_place = fields.Char(string='Tempat Lahir')
    birth_date = fields.Date(string='Tanggal Lahir')
    address = fields.Text(string='Alamat Domisili')
    phone = fields.Char(string='Nomor Telepon/WhatsApp')
    image = fields.Binary(string='Foto Profil', attachment=True)
    image_filename = fields.Char(string='Nama File Foto')
    linkedin = fields.Char(string='LinkedIn')
    instagram = fields.Char(string='Instagram')
    facebook = fields.Char(string='Facebook')

    # Autentikasi
    nik = fields.Char(string='Nomor Induk Karyawan (NIK)', required=True)
    role = fields.Selection([
        ('employee', 'Employee'),
        ('intern', 'Intern'),
        ('freelance', 'Freelance'),
    ], string='Role', default='employee', required=True)
    email = fields.Char(string='Email')
    password = fields.Char(string='Kata Sandi', password=True)
    is_active = fields.Boolean(string='Status Aktif', default=True)

    # Data Pekerjaan
    department = fields.Selection([
        ('it', 'IT Support'),
        ('hrd', 'HRD'),
        ('fin', 'Keuangan'),
        ('mkt', 'Pemasaran'),
        ('ops', 'Operasional'),
    ], string='Departemen', default='it')
    job_title = fields.Char(string='Jabatan')
    position = fields.Char(string='Posisi')
    level = fields.Selection([
        ('staff', 'Staff'),
        ('senior', 'Senior'),
        ('lead', 'Lead'),
        ('manager', 'Manager'),
        ('director', 'Director'),
    ], string='Level')
    join_date = fields.Date(string='Tanggal Masuk', default=fields.Date.context_today)
    basic_salary = fields.Float(string='Gaji Pokok')
    bank_name = fields.Char(string='Nama Bank')
    account_number = fields.Char(string='Nomor Rekening')
    account_holder = fields.Char(string='Nama Pemilik Rekening')

    # Riwayat Pendidikan
    education_ids = fields.One2many(
        'hr.simple.employee.education', 'employee_id',
        string='Riwayat Pendidikan'
    )

    # Dokumen & Arsip
    ktp_doc = fields.Binary(string='KTP', attachment=True)
    ktp_filename = fields.Char(string='Nama File KTP')
    npwp_doc = fields.Binary(string='NPWP', attachment=True)
    npwp_filename = fields.Char(string='Nama File NPWP')
    other_doc = fields.Binary(string='Dokumen Lainnya', attachment=True)
    other_doc_filename = fields.Char(string='Nama File Dokumen')

    _sql_constraints = [
        ('unique_nik', 'unique(nik)', 'NIK sudah terdaftar!'),
    ]
