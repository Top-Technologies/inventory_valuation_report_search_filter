from odoo import fields, models, api


class StockValuationLayer(models.Model):
    _inherit = 'stock.valuation.layer'

    # Stored related fields for direct search/filter in the UI
    location_id = fields.Many2one(
        'stock.location',
        string='Source Location',
        related='stock_move_id.location_id',
        store=True,
        readonly=True,
    )
    location_dest_id = fields.Many2one(
        'stock.location',
        string='Destination Location',
        related='stock_move_id.location_dest_id',
        store=True,
        readonly=True,
    )

    # Virtual field for "combined" location search (matches either source or destination)
    location_search_id = fields.Many2one(
        'stock.location',
        string='Location',
        compute='_compute_location_search_id',
        search='_search_location_search_id',
    )

    def _compute_location_search_id(self):
        """Not stored — only used for display if needed. Picks whichever is internal."""
        for rec in self:
            if rec.location_id.usage == 'internal':
                rec.location_search_id = rec.location_id
            else:
                rec.location_search_id = rec.location_dest_id

    @api.model
    def _search_location_search_id(self, operator, value):
        """Search either source or destination location."""
        return [
            '|',
            ('location_id', operator, value),
            ('location_dest_id', operator, value),
        ]
