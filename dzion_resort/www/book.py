from dzion_resort.www._page import init_page

no_cache = 1


def get_context(context):
	init_page(context, "book")
	settings = context.settings
	context.booking_embed = (settings.get("booking_embed_script") or "").strip()
	context.booking_external = (settings.get("booking_url") or "").strip()
