from odoo import models, fields

class Check(models.Model):
    _name = 'unica.check'
    _description = 'Customer/Supplier Check or Credit Card'
    _order = 'sequence, due_date desc'

    name = fields.Char(string='Reference', required=True)
    partner_id = fields.Many2one('res.partner', string='Customer / Vendor', required=True)
    amount = fields.Monetary(string='Amount', required=True)
    currency_id = fields.Many2one('res.currency', string='Currency')
    issue_date = fields.Date(string='Issue Date')
    due_date = fields.Date(string='Due Date')
    state = fields.Selection([
        ('portfolio', 'In Portfolio'),
        ('banked', 'Given to Bank'),
        ('collected', 'Collected'),
        ('bounced', 'Bounced'),
        ('endorsed', 'Endorsed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='portfolio')

    payment_type = fields.Selection([
        ('check', 'Check'),
        ('credit_card', 'Credit Card')
    ], string='Payment Type', default='check')

    endorsed = fields.Boolean(string='Endorsed (Ciro Edildi)')
    endorsed_partner_id = fields.Many2one('res.partner', string='Endorsed To')
    endorsement_date = fields.Date(string='Endorsement Date')

    card_type = fields.Selection([
        ('visa', 'Visa'),
        ('mastercard', 'Mastercard'),
        ('amex', 'American Express'),
        ('other', 'Other')
    ], string='Card Type')
    reference_code = fields.Char(string='Reference Code')

    note = fields.Text(string='Note')
    check_image = fields.Binary(string="Check Image")
    image_filename = fields.Char("Image Filename")

    sequence = fields.Integer(string="Sequence", default=10)
    active = fields.Boolean(default=True)
