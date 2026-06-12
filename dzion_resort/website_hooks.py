import frappe

from dzion_resort.utils.site import (
	is_gated_marketing_path,
	is_prelaunch_public_path,
	is_staging_site,
	should_show_full_site,
)


def set_landing_page_no_cache():
	"""Prevent stale Redis HTML for public dzion pages."""
	req = getattr(frappe.local, "request", None)
	if not req:
		return
	path = (req.path or "").strip("/")
	if path in ("", "index", "dzion") or path.split("/")[0] in (
		"rooms",
		"book",
		"about",
		"contact",
		"gallery",
		"dining",
		"activities",
		"blog",
		"packages",
		"privacy",
		"terms",
	):
		frappe.local.no_cache = True


def guard_prelaunch_routes():
	"""Block marketing pages on production until site_launched."""
	if is_staging_site() or should_show_full_site():
		return
	req = getattr(frappe.local, "request", None)
	if not req:
		return
	path = req.path or "/"
	if is_prelaunch_public_path(path):
		return
	if is_gated_marketing_path(path):
		frappe.throw("Page not found", frappe.DoesNotExistError)


def set_staging_headers(response=None, request=None):
	"""noindex for staging / pre-launch production + long-cache assets."""
	if response and request and (request.path or "").startswith("/assets/"):
		response.headers["Cache-Control"] = "public, max-age=31536000, immutable"
		return
	if response and (is_staging_site() or not should_show_full_site()):
		response.headers["X-Robots-Tag"] = "noindex, nofollow"


def set_static_asset_cache_headers(response=None, request=None):
	"""Long-cache immutable hashed assets under /assets/."""
	set_staging_headers(response, request)
