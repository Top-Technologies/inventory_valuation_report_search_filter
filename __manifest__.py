{
    'name': 'Inventory Valuation Location Filter',
    'version': '18.0.1.0.0',
    'category': 'Inventory/Inventory',
    'summary': 'Adds location filters to the Inventory Valuation report',
    'description': """
        Adds Source Location, Destination Location, and a combined Location
        filter to the Inventory Valuation report search view.
    """,
    'depends': ['stock_account'],
    'data': [
        'views/stock_valuation_layer_views.xml',
    ],
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
