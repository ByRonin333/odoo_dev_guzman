from odoo import models, fields, api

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