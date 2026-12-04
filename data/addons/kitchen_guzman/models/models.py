from odoo import models, fields, api


class Dish(models.Model):
    _name = 'kitchen_guzman.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string="Platos")
    description = fields.Text(string="Descripción")
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

