from dzion_resort.www._page import init_page

no_cache = 1


def get_context(context):
	init_page(context, "activities")
