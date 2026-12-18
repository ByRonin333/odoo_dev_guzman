import logging

from odoo import models, fields, api
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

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
        default=fields.Date.context_today,
        help="Fecha y hora de la disponibilidad del Menú"
    )

    end_date = fields.Date(
        string="Fecha de fin",
        help="Fecha y hora de finalización del Menú"
    )

    total_price = fields.Float(
        string="Precio Total",
        compute="_compute_total_price",
        store=True,
        help="Importe completo del menú"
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

    user_id = fields.Many2one(
        'res.users',
        string="Responsable",
        default=lambda self: self.env.user,
        help="Persona responsable de la tarea"
    )

    # ***** Campos Computados *****
    @api.depends('dish_ids.final_price')
    def _compute_total_price(self):
        total = 0.0
        for menu in self:
            for dish in menu.dish_ids:
                total += dish.final_price
        menu.total_price = total
    
    # ***** VALIDACIONES *****
    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for menu in self:
            if menu.end_date and menu.end_date < menu.start_date:
                raise ValidationError(
                    "La fecha fin de disponibilidad de un menu, no puede ser menor que su fecha de inicio."
                )
    
    @api.constrains('is_active', 'dish_ids')
    def _check_dishis(self):
        for menu in self:
            if menu.is_active and not menu.dish_ids:
                raise ValidationError(
                    "Este menú tiene que tener como minimo un plato en la carta."
                )