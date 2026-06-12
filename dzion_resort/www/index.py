import frappe

from dzion_resort.rooms.repository import get_published_rooms
from dzion_resort.www.www_context import enrich_context

no_cache = 1


def get_context(context):
	enrich_context(context, page_key="home")

	if context.show_coming_soon:
		context.show_countdown = bool(context.settings.launch_date)
		context.launch_date_iso = (
			context.settings.launch_date.isoformat() if context.settings.launch_date else ""
		)
		context.title = context.page_meta.get("title") or "D-Zion Resort Coorg — Coming Soon"
	else:
		context.body_extra_class = "dzion-body--site"
		context.rooms = get_published_rooms()[:3]
		context.title = context.page_meta.get("title") or "Dzion Resort Coorg — Luxury Resort in Coorg"


def _published_rooms(limit=12):
	if not frappe.db.exists("DocType", "Dzion Room Type"):
		return []
	try:
		return frappe.get_all(
			"Dzion Room Type",
			filters={"published": 1},
			fields=["name", "title", "route", "description", "capacity"],
			order_by="modified desc",
			limit=limit,
		)
	except Exception:
		return []
