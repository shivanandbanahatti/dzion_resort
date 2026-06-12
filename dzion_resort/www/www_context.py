"""Shared website page context for Dzion Resort marketing pages."""

from __future__ import annotations

import os

import frappe
from frappe.utils import get_url
from frappe.utils.jinja_globals import bundled_asset

from dzion_resort.dzion_resort.doctype.resort_settings.resort_settings import get_settings
from dzion_resort.dzion_resort.doctype.resort_social_link.resort_social_link import (
	get_active_social_links,
)
from dzion_resort.seo.meta_generator import get_meta_for_route, resolve_route_key
from dzion_resort.utils.site import booking_href, is_staging_site, should_show_full_site

DEFAULT_HERO_VIDEO_URL = "/assets/dzion_resort/12454575.mp4"


def _abs_url(path: str | None) -> str:
	if not path:
		return ""
	p = str(path).strip()
	if p.startswith("http://") or p.startswith("https://"):
		return p
	return get_url(p)


def _asset_version(app_path: str) -> int:
	if os.path.isfile(app_path):
		return int(os.path.getmtime(app_path))
	return 1


def enrich_context(context, *, page_key: str | None = None, base_template: str | None = None):
	"""Populate standard template variables for public pages."""
	settings = get_settings()
	social_links = get_active_social_links()

	context.settings = settings
	context.social_links = social_links
	context.is_staging = is_staging_site()
	context.site_launched = should_show_full_site()
	context.booking_href = booking_href(settings)

	og = settings.get("og_image") or ""
	context.og_image = _abs_url(og) if og else ""

	poster = settings.get("video_poster") or ""
	context.video_poster_url = _abs_url(poster) if poster else ""

	path = frappe.request.path if getattr(frappe, "request", None) else "/"
	context.request_path = path
	context.page_key = page_key or resolve_route_key(path) or "home"

	og_for_meta = context.og_image or context.video_poster_url or _abs_url(
		"/assets/dzion_resort/images/video-poster.svg"
	)
	page_meta = dict(get_meta_for_route(path, og_image_url=og_for_meta))
	if settings.meta_title and context.page_key == "home" and not should_show_full_site():
		page_meta["title"] = settings.meta_title
		page_meta["og_title"] = settings.meta_title
		page_meta["twitter_title"] = settings.meta_title
	elif settings.meta_title and context.page_key == "home":
		page_meta["title"] = settings.meta_title.replace("Coming Soon", "Luxury Resort in Coorg")
		page_meta["og_title"] = page_meta["title"]
		page_meta["twitter_title"] = page_meta["title"]
	if settings.meta_description:
		page_meta["description"] = settings.meta_description
		page_meta["og_description"] = settings.meta_description
		page_meta["twitter_description"] = settings.meta_description

	context.page_meta = page_meta
	context.title = page_meta.get("title") or "Dzion Resort Coorg"
	context.description = page_meta.get("description") or ""

	video_url = (settings.video_url or "").strip() or DEFAULT_HERO_VIDEO_URL
	context.hero_video_url = video_url
	context.is_mp4 = ".mp4" in video_url.lower()

	if settings.whatsapp:
		context.whatsapp_url = f"https://wa.me/{settings.whatsapp}"
	else:
		context.whatsapp_url = ""

	app_root = frappe.get_app_path("dzion_resort")
	context.dzion_css_v = _asset_version(os.path.join(app_root, "public", "css", "dzion.css"))
	context.dzion_site_css_v = _asset_version(os.path.join(app_root, "public", "css", "dzion-site.css"))
	context.dzion_js_v = _asset_version(os.path.join(app_root, "public", "js", "dzion.js"))
	context.dzion_site_js_v = _asset_version(os.path.join(app_root, "public", "js", "dzion-site.js"))

	context.dzion_stylesheet_hrefs = [
		bundled_asset("/assets/dzion_resort/css/dzion.css"),
		bundled_asset("/assets/dzion_resort/css/dzion-site.css"),
	]
	context.dzion_script_hrefs = [
		bundled_asset("/assets/dzion_resort/js/dzion.js"),
		bundled_asset("/assets/dzion_resort/js/dzion-site.js"),
	]

	if base_template:
		context.base_template_path = base_template

	context.show_countdown = bool(settings.launch_date) and not should_show_full_site()
	context.launch_date_iso = settings.launch_date.isoformat() if settings.launch_date else ""
	context.show_coming_soon = not should_show_full_site()

	return context
