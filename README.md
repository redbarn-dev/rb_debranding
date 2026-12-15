# rb_debranding

Odoo 20 add-ons that remove Odoo's "Powered by Odoo" promotion from Red Barn
client tenants. Installed on the Odoo 20 multi-tenant host
(`odoo-mt-redbarn-club`) under `/opt/odoo20/addons-rb/rb/`.

| Module | Depends | Removes |
|---|---|---|
| `rb_debranding` | web | "Powered by Odoo · Create a free website" in the website footer; hides the "Powered by Odoo" link on the login page (CSS, because the link isn't in every install's login template) |
| `rb_debranding_portal` | rb_debranding, portal | "Powered by Odoo" in the customer portal sidebar |
| `rb_debranding_mail` | rb_debranding, mail | "Powered by Odoo" in notification emails (`mail_notification_layout` and `mail_notification_light`). The Unfollow link is kept, with the same `mail_unfollow` span id other views hook into |
| `rb_debranding_digest` | rb_debranding, digest | "Powered by Odoo" in digest emails |

All four are `auto_install`: `rb_debranding` installs on every new database,
and each of the others installs as soon as the app it patches is installed.
So new tenants are debranded with no extra step.

The inheriting views use `priority="99"` so they apply after other modules'
changes to the same templates.

## Install on an existing database

Copy the four folders into an addons path (on the host: `/opt/odoo20/addons-rb/rb/`), then:

```bash
odoo20-run -d <db> -i rb_debranding,rb_debranding_portal,rb_debranding_mail,rb_debranding_digest --stop-after-init
```

## Not covered

The hidden `<meta name="generator" content="Odoo">` tag in page HTML.

## License

LGPL-3
