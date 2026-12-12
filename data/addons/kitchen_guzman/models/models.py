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

    category_id = fields.Many2one(
        'kitchen_guzman.category',
        string="Categorías",
        ondelete='set null',
        help="Categorías a las cuales pertenece varios platos"
    )

    menu_ids = fields.Many2many(
        'kitchen_guzman.menu',
        string="Menús",
        help="Menús los cuales tienen estos Platos"
    )

    ingredient_ids = fields.Many2many(
        'kitchen_guzman.ingredient',
        string="Ingredientes",
        help="Ingredientes que compone a estos Platos"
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

    dish_ids = fields.One2many(
        'kitchen_guzman.dish',
        'category_id',
        help="Platos que pertenecen a una categoría"
    )

class menu(models.Model):
    _name = 'kitchen_guzman.menu'
    _description = 'Menus de las cocinas'

    name = fields.Char(
        string="Nombre"
    )

    description = fields.Text(
        string="Descripción"
    )

    menu_type = fields.Selection(
        selection=[
            ('daily', 'Diario'),
            ('weekend', 'Semana'),
            ('tasting', 'Degustación'),
        ],
        string="Tipo Menú",
        help="Su tipo de disponibilidad"
    )

    start_date = fields.Date(
        string="Fecha de inicio",
        required=True,
        help="Fecha y hora de la disponibilidad del Menú"
    )

    end_date = fields.Date(
        string="Fecha de fin",
        help="Fecha y hora de finalización del Menú"
    )

    is_active = fields.Boolean(
        string="Activo",
        help="Indica si el Menú aún esta disponible"
    )

    dish_ids = fields.Many2many(
        'kitchen_guzman.dish',
        string="Platos",
        help="Platos que pertenecen a los Menús"
    )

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
