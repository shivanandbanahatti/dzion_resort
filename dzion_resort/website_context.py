"""Inject shared variables into every public website page context."""

from __future__ import annotations

from dzion_resort.utils.site import booking_href, is_staging_site, should_show_full_site


def update_website_context(context):
	context.is_staging = is_staging_site()
	context.site_launched = should_show_full_site()
	context.show_coming_soon = not should_show_full_site()

	if context.get("booking_href"):
		return

	try:
		import frappe

		settings = frappe.get_single("Resort Settings")
	except Exception:
		settings = None

	context.booking_href = booking_href(settings) if settings else "/book"
