from dzion_resort.rooms.repository import get_published_rooms
from dzion_resort.www._page import init_page

no_cache = 1


def get_context(context):
	init_page(context, "gallery")
	rooms = get_published_rooms()
	context.gallery_sections = [
		{"title": room["title"], "slug": room["slug"], "images": room["gallery"][:12]}
		for room in rooms
		if room.get("gallery")
	]
