import frappe


def set_landing_page_no_cache():
	"""Prevent stale Redis HTML for the coming-soon page.

	Frappe's ``cache_html`` still *reads* ``website_page::…`` from cache even when
	``www/index.py`` sets ``no_cache = 1`` (that flag only skips *writing*). Cached
	HTML can be missing stylesheet links or hero markup, which looks like CSS/video
	“disappearing” on every other hard refresh.
	"""
	req = getattr(frappe.local, "request", None)
	if not req:
		return
	path = (req.path or "").strip("/")
	if path in ("", "index", "dzion"):
		frappe.local.no_cache = True


def set_static_asset_cache_headers(response=None, request=None):
	"""Long-cache immutable hashed assets under /assets/ (Core Web Vitals helper)."""
	if not response or not request:
		return
	try:
		path = request.path or ""
	except Exception:
		return
	if path.startswith("/assets/"):
		response.headers["Cache-Control"] = "public, max-age=31536000, immutable"
