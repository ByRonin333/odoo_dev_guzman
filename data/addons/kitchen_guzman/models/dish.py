import logging

from odoo import models, fields, api
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

class Dish(models.Model):
    _name = 'kitchen_guzman.dish'
    _description = 'Plato de la carta'

    _name_unique = models.Constraint(
        'UNIQUE(name)',
        "Ya existe un plato con ese nombre."
    )

    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Es el Identificador del Plato"
    )
    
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

    discount = fields.Float(
        string="Descuento (%)",
        help="Plato con oferta"
    )

    price_with_vat = fields.Float(
        string="Precio con IVA",
        compute="_compute_price_with_vat",
        help="Precio del plato más el IVA"
    )

    final_price = fields.Float(
        string="Precio Total",
        compute="_compute_final_price",
        store=True,
        help="Precio completo del Plato"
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

    def _default_category(self):
        category = self.env['kitchen_guzman.category'].search(
            [('name', '=', 'Sin clasificar')],
            limit=1
        )
        if not category:
             _logger.warning("No existe la categoria con nombre: Sin clasificar")
        return category

    category_id = fields.Many2one(
        'kitchen_guzman.category',
        string="Categorías",
        default=_default_category,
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

    @api.depends('category_id.name')
    def _compute_code(self):
        for dish in self:
            if not dish._origin.id:
                dish.code = False
            elif not dish.category_id:
                dish.code = "PLT_" + str(dish._origin.id)
            else:
                dish.code = dish.category_id.name[:3].upper() + "_" + str(dish._origin.id)

    # ***** Campos Computados *****
    @api.depends('price')
    def _compute_price_with_vat(self):
        for dish in self:
            if dish.price <= 0:
                dish.price_with_vat = 0.00
            else:
                dish.price_with_vat = dish.price * 1.10
    
    @api.depends('price', 'discount')
    def _compute_final_price(self):
        for dish in self:
            if dish.discount <= 0:
                dish.final_price = dish.price
            else:
                dish.final_price = dish.price * (1 - dish.discount / 100.0)

    # ***** VALIDACIONES *****
    @api.constrains('price')
    def _check_price(self):
        for dish in self:
            if dish.price and dish.price < 0:
                raise ValidationError(
                    "El precio del plato debe ser mayor de 0."
                )
    
    @api.constrains('preparation_time')
    def _check_preparation_time(self):
        for dish in self:
            if dish.preparation_time and not 1 <= dish.preparation_time <= 240:
                raise ValidationError(
                    "El tiempo de preparación debe ser mayor a 1 y menor de 240 minutos."
                )

    @api.constrains('discount')
    def _check_discount(self):
        for dish in self:
            if dish.discount and not 0 <= dish.discount <= 100:
                raise ValidationError(
                    "El descuento debe ser de un valor de al menos del 0 porciento o menor e igual a 100 porciento."
                )