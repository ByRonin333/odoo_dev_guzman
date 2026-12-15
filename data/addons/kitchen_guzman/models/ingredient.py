from odoo import models, fields, api

class ingredient(models.Model):
    _name = 'kitchen_guzman.ingredient'
    _description = 'Ingredientes de los platos'

    name = fields.Char(
        string="Nombre"
    )

    is_allergen = fields.Boolean(
        string="Alergeno",
        help="Indica si el Ingrediente es de un tipo de alergeno(Gluten, Lacteo, etc.)"
    )

    description = fields.Text(
        string="Descripción"
    )

    dish_ids = fields.Many2many(
        'kitchen_guzman.dish',
        string="Platos",
        help="Platos los cuales contienen estos Ingredientes"
    )
