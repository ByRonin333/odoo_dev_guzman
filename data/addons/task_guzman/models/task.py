from odoo import models, fields, api
from datetime import timedelta

class Task(models.Model):
#   Nombre y descripcion del modelo ¡¡¡NO BORRAR!!!
    _name = 'task_guzman.task'
    _description = 'Tareas de desarrollo'

    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir del sprint"
    )

    name = fields.Char(
        string="Nombre"
    )

    description = fields.Text(
        string="Descripción"
    )

    start_date = fields.Date(
        string="Fecha de inicio",
        required=True,
        help="Fecha y hora de inicio de la tarea"
    )

    end_date = fields.Date(
        string="Fecha de fin",
        help="Fecha y hora de finalización de la tarea"
    )

    is_done = fields.Boolean(
        string="Finalizada",
        help="Indica si la tarea ha sido finalizada o no"
    )

    priority = fields.Selection(
        selection=[
            ('low', 'Baja'),
            ('medium', 'Media'),
            ('high', 'Alta'),
        ],
        string="Prioridad",
        help="Prioridad de la tarea"
    )

    sprint_id = fields.Many2one(
        'task_guzman.sprint',
        string="Sprint",
        ondelete='set null',
        help="Sprint al que pertenece esta tarea"
    )

    technology_ids = fields.Many2many(
        'task_guzman.technology',
        string="Tecnologías",
        help="Tecnologías que se usan en esta tarea"
    )
    
    # ***** Campos Computados *****
    @api.depends('sprint_id.name')
    def _compute_code(self):
        for task in self:
            if not task._origin.id:
                task.code = False
            elif not task.sprint_id:
                task.code = "TSK_" + str(task._origin.id)
            else:
                task.code = task.sprint_id.name.upper() + "_" + str(task._origin.id)

#   @api.depends('value')
#       def _value_pc(self):
#           for record in self:
#               record.value2 = float(record.value) / 100