import frappe

from dzion_resort.rooms.repository import get_published_rooms, get_room_by_slug
from dzion_resort.www._page import init_page

no_cache = 1


def get_context(context):
	slug = (frappe.form_dict.slug or "").strip().lower()
	room = get_room_by_slug(slug)
	if not room:
		frappe.throw("Page not found", frappe.DoesNotExistError)

	init_page(context, f"room_{slug}")
	context.room = room
	context.title = f"{room['title']} | Dzion Resort Coorg"
	context.description = room.get("description") or ""
	context.other_rooms = [r for r in get_published_rooms() if r["slug"] != slug][:3]
