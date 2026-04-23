# -*- coding: utf-8 -*-
from odoo import models, fields, api

class AutoDocBrand(models.Model):
    _name = 'autodoc.brand'
    _description = 'Auto-Doc Brand'
    
    name = fields.Char(string='Nome', required=True)
    slug = fields.Char(string='Slug', required=True, index=True)
    active = fields.Boolean(string='Ativo', default=True)
    product_ids = fields.One2many('autodoc.product', 'brand_id', string='Produtos')
    
    _sql_constraints = [
        ('unique_name', 'unique(name)', 'A marca deve ser única!'),
    ]
