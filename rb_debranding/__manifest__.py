{
    "name": "RB Debranding",
    "summary": "Removes Odoo 'Powered by' promotion",
    "author": "Red Barn",
    "website": "https://www.mythinkredbarn.com",
    "version": "20.0.1.0.0",
    "category": "Hidden/Tools",
    "license": "LGPL-3",
    "depends": ["web"],
    "data": ["views/templates.xml"],
    "assets": {"web.assets_frontend": ["rb_debranding/static/src/scss/debranding.scss"]},
    "installable": True,
    "auto_install": True,
}
