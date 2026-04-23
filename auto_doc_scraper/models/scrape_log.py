# -*- coding: utf-8 -*-
from odoo import models, fields, api

class ScrapeLog(models.Model):
    _name = 'autodoc.scrape.log'
    _description = 'Scrape Log'
    
    run_id = fields.Many2one('autodoc.scrape.run', string='Scrape Run', required=True)
    level = fields.Selection([
        ('info', 'Info'),
        ('warn', 'Aviso'),
        ('error', 'Erro'),
    ], string='Nível', default='info')
    message = fields.Text(string='Mensagem', required=True)
    created_at = fields.Datetime(string='Criado em', default=fields.Datetime.now)
