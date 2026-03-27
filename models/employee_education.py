# -*- coding: utf-8 -*-
from odoo import models, fields


class EmployeeEducation(models.Model):
    _name = 'hr.simple.employee.education'
    _description = 'Riwayat Pendidikan Karyawan'

    employee_id = fields.Many2one(
        'hr.simple.employee',
        string='Karyawan',
        required=True,
        ondelete='cascade',
    )
    jenjang = fields.Selection([
        ('sma', 'SMA/SMK'),
        ('d3', 'D3'),
        ('s1', 'S1'),
        ('s2', 'S2'),
        ('s3', 'S3'),
    ], string='Jenjang', required=True)
    university = fields.Char(string='Perguruan Tinggi', required=True)
    major = fields.Char(string='Jurusan')
    edu_status = fields.Selection([
        ('undergraduate', 'Undergraduate (Sedang Berjalan)'),
        ('graduate', 'Graduate (Lulus)'),
    ], string='Status', default='graduate')
    graduation_year = fields.Integer(string='Tahun Lulus')
