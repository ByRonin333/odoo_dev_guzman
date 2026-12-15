from odoo import models, fields, api

class category(models.Model):
    _name = 'kitchen_guzman.category'
    _description = 'Categorías de los Platos'

    name = fields.Char(
        string="Nombre de la Categoria",
        required=True,
        help="Categoria del Plato"
    )

    dish_ids = fields.One2many(
        'kitchen_guzman.dish',
        'category_id',
        help="Platos que pertenecen a una categoría"
    )
