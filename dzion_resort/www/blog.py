from dzion_resort.www._page import init_page, published_blog_posts

no_cache = 1


def get_context(context):
	init_page(context, "blog")
	context.posts = published_blog_posts()
