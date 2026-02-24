from odoo import models, fields

class CashFlowForecast(models.Model):
    _name = 'cash.flow.forecast'
    _description = 'Cash Flow Forecast'

    name = fields.Char(string="Name", required=True)
    date = fields.Date(string="Date")
    amount = fields.Float(string="Amount")
    notes = fields.Text(string="Notes")