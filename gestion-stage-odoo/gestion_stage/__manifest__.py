{
    'name': 'Stage',
    'summary': 'Module de gestion des demandes et des conventions de stage',
    'description': """Ce module permet de gérer les demandes et les conventions de stage dans une école.""",
    'version': '19.0.1.0',
    'category': 'Education',
    'author': 'Etudiant',
    'website': "http://ensao.ump.ma/fr",
    'depends': ['base'],  
    'data': [
        'security/ir.model.access.csv',
        'views/gestion_stage_views.xml',
    ],
    'application': True,
    'license': 'LGPL-3',
    'sequence': -1,
    'installable': True,
    'auto-update': True,
}