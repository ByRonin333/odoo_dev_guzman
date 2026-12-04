# from odoo import http


# class KitchenGuzman(http.Controller):
#     @http.route('/kitchen_guzman/kitchen_guzman', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/kitchen_guzman/kitchen_guzman/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('kitchen_guzman.listing', {
#             'root': '/kitchen_guzman/kitchen_guzman',
#             'objects': http.request.env['kitchen_guzman.kitchen_guzman'].search([]),
#         })

#     @http.route('/kitchen_guzman/kitchen_guzman/objects/<model("kitchen_guzman.kitchen_guzman"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('kitchen_guzman.object', {
#             'object': obj
#         })

