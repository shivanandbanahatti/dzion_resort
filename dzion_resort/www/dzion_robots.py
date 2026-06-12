import frappe

from dzion_resort.utils.site import is_staging_site

no_cache = 1
base_template_path = "www/dzion_robots.txt"

_PROD_DEFAULT = """User-agent: *
Allow: /
Disallow: /api/
Disallow: /private/
Disallow: /login
Disallow: /app/

Sitemap: https://dzionresortcoorg.com/sitemap.xml
"""

_STAGING_DEFAULT = """User-agent: *
Disallow: /
"""


def get_context(context):
	if is_staging_site():
		context.robots_txt = _STAGING_DEFAULT
		return context
	ws = frappe.db.get_single_value("Website Settings", "robots_txt")
	context.robots_txt = (ws or "").strip() or _PROD_DEFAULT
	return context
