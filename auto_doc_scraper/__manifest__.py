# -*- coding: utf-8 -*-
{
    'name': 'Auto-Doc Scraper',
    'version': '1.0.0',
    'category': 'Inventory',
    'summary': 'Scraper de peças automóvel',
    'depends': ['base', 'product'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu_views.xml',
        'views/product_views.xml',
        'views/category_views.xml',
        'views/brand_views.xml',
        'views/scrape_run_views.xml',
        'views/scrape_log_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
