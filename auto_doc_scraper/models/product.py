# -*- coding: utf-8 -*-
from odoo import models, fields, api

class AutoDocProduct(models.Model):
    _name = 'autodoc.product'
    _description = 'Auto-Doc Product'
    
    name = fields.Char(string='Nome', required=True)
    slug = fields.Char(string='Slug', required=True)
    sku = fields.Char(string='SKU', required=True, index=True)
    mpn = fields.Char(string='MPN')
    brand_id = fields.Many2one('autodoc.brand', string='Marca')
    category_id = fields.Many2one('autodoc.category', string='Categoria')
    description = fields.Text(string='Descrição')
    price = fields.Float(string='Preço')
    currency = fields.Char(string='Moeda', default='EUR')
    availability = fields.Char(string='Disponibilidade')
    seller = fields.Char(string='Vendedor')
    image_urls = fields.Text(string='URLs Imagens')
    source_url = fields.Char(string='URL Fonte', required=True)
    scraped_at = fields.Datetime(string='Data Scrape')
    active = fields.Boolean(string='Ativo', default=True)
    
    _sql_constraints = [
        ('unique_sku', 'unique(sku)', 'O SKU deve ser único!'),
    ]
