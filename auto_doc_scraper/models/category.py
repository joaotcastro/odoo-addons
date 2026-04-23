# -*- coding: utf-8 -*-
from odoo import models, fields, api

class AutoDocCategory(models.Model):
    _name = 'autodoc.category'
    _description = 'Auto-Doc Category'
    
    name = fields.Char(string='Nome', required=True)
    slug = fields.Char(string='Slug', required=True, index=True)
    parent_id = fields.Many2one('autodoc.category', string='Categoria Pai')
    product_count = fields.Integer(string='Nº Produtos', default=0)
    active = fields.Boolean(string='Ativo', default=True)
    product_ids = fields.One2many('autodoc.product', 'category_id', string='Produtos')
    
    _sql_constraints = [
        ('unique_slug', 'unique(slug)', 'O slug deve ser único!'),
    ]
