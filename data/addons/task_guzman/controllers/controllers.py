# from odoo import http


# class TaskGuzman(http.Controller):
#     @http.route('/task_guzman/task_guzman', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/task_guzman/task_guzman/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('task_guzman.listing', {
#             'root': '/task_guzman/task_guzman',
#             'objects': http.request.env['task_guzman.task_guzman'].search([]),
#         })

#     @http.route('/task_guzman/task_guzman/objects/<model("task_guzman.task_guzman"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('task_guzman.object', {
#             'object': obj
#         })

