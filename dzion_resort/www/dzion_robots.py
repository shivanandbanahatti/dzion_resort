import frappe

no_cache = 1
base_template_path = "www/dzion_robots.txt"

_DEFAULT = """User-agent: *
Allow: /
Disallow: /api/
Disallow: /private/
Disallow: /login
Disallow: /app/

Sitemap: https://dzionresortcoorg.com/sitemap.xml
"""


def get_context(context):
	ws = frappe.db.get_single_value("Website Settings", "robots_txt")
	context.robots_txt = (ws or "").strip() or _DEFAULT
	return context
