# -*- coding: utf-8 -*-
{
    'name': 'Manajemen Karyawan (CRUD)',
    'version': '1.0',
    'category': 'Human Resources',
    'summary': 'Modul CRUD untuk mengelola data karyawan',
    'author': 'Hilman Zahrawa Budiarto',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/employee_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
