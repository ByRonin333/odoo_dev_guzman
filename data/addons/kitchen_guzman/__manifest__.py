{
    'name': "kitchen_guzman",

    'summary': "Gestor de cocina",

    'description': """
Esta es un modelo para gestionar una lista de cocina
    """,

    'author': "Guzman Pla",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Tools',
    'version': '0.1',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.access.csv',
        'views/dish_view.xml',
        'views/category_view.xml',
        'views/menu_view.xml',
        'views/ingredient_view.xml',
        'views/menus.xml',
    ],

    'application': True,
    'sequence': '-2',
}

