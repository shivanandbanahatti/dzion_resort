from dzion_resort.rooms.repository import get_published_rooms, get_room_categories
from dzion_resort.www._page import init_page

no_cache = 1


def get_context(context):
	init_page(context, "rooms")
	context.rooms = get_published_rooms()
	context.room_categories = get_room_categories(context.rooms)
