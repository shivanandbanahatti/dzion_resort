import os

import frappe
from frappe.utils import get_url
from frappe.utils.jinja_globals import bundled_asset

from dzion_resort.dzion_resort.doctype.resort_settings.resort_settings import get_settings
from dzion_resort.dzion_resort.doctype.resort_social_link.resort_social_link import (
	get_active_social_links,
)
from dzion_resort.seo.meta_generator import get_meta_for_route, resolve_route_key

no_cache = 1

# Default hero video lives in the app's public assets so the landing page highlights the resort itself.
# Replace anytime in Resort Settings -> Video URL.
DEFAULT_HERO_VIDEO_URL = "/assets/dzion_resort/12454575.mp4"


def _abs_url(path: str | None) -> str:
	if not path:
		return ""
	p = str(path).strip()
	if p.startswith("http://") or p.startswith("https://"):
		return p
	return get_url(p)


def get_context(context):
	settings = get_settings()
	social_links = get_active_social_links()

	context.settings = settings
	context.social_links = social_links

	og = settings.get("og_image") or ""
	context.og_image = _abs_url(og) if og else ""

	poster = settings.get("video_poster") or ""
	context.video_poster_url = _abs_url(poster) if poster else ""

	path = frappe.request.path if getattr(frappe, "request", None) else "/"
	context.request_path = path
	context.page_key = resolve_route_key(path) or "home"
	og_for_meta = context.og_image or context.video_poster_url or _abs_url("/assets/dzion_resort/images/video-poster.svg")
	page_meta = dict(get_meta_for_route(path, og_image_url=og_for_meta))
	if settings.meta_title:
		page_meta["title"] = settings.meta_title
		page_meta["og_title"] = settings.meta_title
		page_meta["twitter_title"] = settings.meta_title
	if settings.meta_description:
		page_meta["description"] = settings.meta_description
		page_meta["og_description"] = settings.meta_description
		page_meta["twitter_description"] = settings.meta_description
	context.page_meta = page_meta
	context.title = page_meta.get("title") or "D-Zion Resort Coorg — Coming Soon"
	context.description = page_meta.get("description") or ""

	context.show_countdown = bool(settings.launch_date)
	context.launch_date_iso = settings.launch_date.isoformat() if settings.launch_date else ""

	video_url = (settings.video_url or "").strip()
	if not video_url:
		video_url = DEFAULT_HERO_VIDEO_URL
	context.hero_video_url = video_url
	context.is_mp4 = bool(video_url)

	if settings.whatsapp:
		context.whatsapp_url = f"https://wa.me/{settings.whatsapp}"
	else:
		context.whatsapp_url = ""

	# include_style() emits <link href="/assets/.../dzion.css"> with no ?v= — browsers cache forever.
	css_path = frappe.get_app_path("dzion_resort", "public", "css", "dzion.css")
	context.dzion_css_v = int(os.path.getmtime(css_path)) if os.path.isfile(css_path) else 1
	hrefs = [bundled_asset(link) for link in (context.get("web_include_css") or [])]
	if not hrefs:
		hrefs = [bundled_asset("/assets/dzion_resort/css/dzion.css")]
	context.dzion_stylesheet_hrefs = hrefs

	js_path = frappe.get_app_path("dzion_resort", "public", "js", "dzion.js")
	context.dzion_js_v = int(os.path.getmtime(js_path)) if os.path.isfile(js_path) else 1
	js_hrefs = [bundled_asset(link) for link in (context.get("web_include_js") or [])]
	if not js_hrefs:
		js_hrefs = [bundled_asset("/assets/dzion_resort/js/dzion.js")]
	context.dzion_script_hrefs = js_hrefs
