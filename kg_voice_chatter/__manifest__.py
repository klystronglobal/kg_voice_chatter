# -*- coding: utf-8 -*-
{
    'name': 'KG Voice Chatter',
    'version': '18.0.1.0.0',
    'category': 'Productivity/Discuss',
    'summary': 'Enable native voice recording in the Chatter for all models.',
    'description': """
        This module unlocks the native Odoo Voice Recording feature, which is 
        usually restricted to the Discuss app, allowing users to record and 
        play voice messages directly from the Chatter in any model 
        (e.g., Sale Orders, Partners, Tasks).
    """,
    "author": "Klystron Global",
    'company': 'Klystron Global',
    'maintainer': 'Bavuka',
    'price': 10,
    "currency": "USD",
    'images': ["static/description/thumbnail.gif"],
    "website": "https://www.klystronglobal.com",
    'depends': ['mail'],
    'data': [],
    'assets': {
        'web.assets_backend': [
            'kg_voice_chatter/static/src/xml/composer_patch.xml',
            'kg_voice_chatter/static/src/xml/voice_player_patch.xml',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
