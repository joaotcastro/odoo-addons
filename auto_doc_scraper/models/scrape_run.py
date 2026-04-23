# -*- coding: utf-8 -*-
from odoo import models, fields, api

class ScrapeRun(models.Model):
    _name = 'autodoc.scrape.run'
    _description = 'Scrape Run'
    
    name = fields.Char(string='Nome', default='Novo Scrape')
    status = fields.Selection([
        ('idle', 'Parado'),
        ('running', 'A correr'),
        ('completed', 'Completo'),
        ('error', 'Erro'),
    ], string='Status', default='idle')
    started_at = fields.Datetime(string='Iniciado em')
    completed_at = fields.Datetime(string='Completado em')
    products_scraped = fields.Integer(string='Produtos Scrapeados', default=0)
    pages_scraped = fields.Integer(string='Páginas Scrapeadas', default=0)
    error_message = fields.Text(string='Mensagem de Erro')
    config = fields.Text(string='Configuração')
    log_ids = fields.One2many('autodoc.scrape.log', 'run_id', string='Logs')
    active = fields.Boolean(string='Ativo', default=True)
    
    def action_start_scrape(self):
        self.ensure_one()
        self.write({'status': 'running', 'started_at': fields.Datetime.now()})
        return True
    
    def action_stop_scrape(self):
        self.ensure_one()
        self.write({'status': 'idle', 'completed_at': fields.Datetime.now()})
        return True
