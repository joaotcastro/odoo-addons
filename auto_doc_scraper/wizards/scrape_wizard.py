# -*- coding: utf-8 -*-
from odoo import models, fields, api

class ScrapeWizard(models.TransientModel):
    _name = 'autodoc.scrape.wizard'
    _description = 'Scrape Wizard'
    
    category_ids = fields.Many2many('autodoc.category', string='Categorias')
    max_pages = fields.Integer(string='Máx Páginas', default=5)
    
    def action_start(self):
        self.ensure_one()
        run = self.env['autodoc.scrape.run'].create({
            'name': f'Scrape {fields.Datetime.now()}',
            'status': 'running',
            'started_at': fields.Datetime.now(),
            'config': f'Categorias: {self.category_ids.mapped("name")}, Páginas: {self.max_pages}',
        })
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'autodoc.scrape.run',
            'res_id': run.id,
            'view_mode': 'form',
            'target': 'current',
        }
