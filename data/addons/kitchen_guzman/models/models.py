from odoo import models, fields, api

class Dish(models.Model):
    _name = 'kitchen_guzman.dish'
    _description = 'Plato de la carta'

    name = fields.Char(
        string="Nombre"
    )

    description = fields.Text(
        string="Descripción"
    )

    price = fields.Float(
        string="Precio",
        required=True,
        help="Precio del plato"
    )

    preparation_time = fields.Integer(
        string="Tiempo de Preparación",
        help="Tiempo de Preparación en Minutos"
    )

    available = fields.Boolean(
        string="Disponible",
        default=True,
        help="Plato Disponible"
    )
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

class category(models.Model):
    _name = 'kitchen_guzman.category'
    _description = 'Categorías de los Platos'

    name = fields.Char(
        string="Nombre de la Categoria",
        required=True,
        help="Categoria del Plato"
    )

