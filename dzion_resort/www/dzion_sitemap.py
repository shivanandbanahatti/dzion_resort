"""Custom XML sitemap for dzionresortcoorg.com — static routes + web-view DocTypes."""

from __future__ import annotations

from urllib.parse import quote

import frappe
from frappe.utils import get_url, nowdate

no_cache = 1
base_template_path = "www/dzion_sitemap.xml"
sitemap = 1


def _loc(path: str) -> str:
	p = (path or "/").strip() or "/"
	if p == "/":
		return get_url("/").rstrip("/") + "/"
	raw = quote(p.encode("utf-8"))
	return get_url(raw)


def _append(
	out: list[dict],
	path: str,
	*,
	changefreq: str,
	priority: str,
	lastmod: str | None = None,
):
	out.append(
		{
			"loc": _loc(path),
			"lastmod": lastmod or nowdate(),
			"changefreq": changefreq,
			"priority": priority,
		}
	)


def _add_doctype_routes(out: list[dict], doctype: str, changefreq: str, priority: str):
	if not frappe.db.exists("DocType", doctype):
		return
	meta = frappe.get_meta(doctype)
	cond = meta.is_published_field
	if not cond:
		return
	try:
		rows = frappe.get_all(
			doctype,
			fields=["route", "modified"],
			filters={cond: 1, "route": ("!=", "")},
		)
	except Exception:
		return
	for row in rows:
		route = (row.get("route") or "").strip().strip("/")
		if not route:
			continue
		mod = row.get("modified")
		if hasattr(mod, "strftime"):
			lastmod = mod.strftime("%Y-%m-%d")
		else:
			lastmod = str(mod)[:10] if mod else nowdate()
		_append(out, f"/{route}", changefreq=changefreq, priority=priority, lastmod=lastmod)


def get_context(context):
	from dzion_resort.utils.site import should_show_full_site

	links: list[dict] = []

	# Homepage
	_append(links, "/", changefreq="weekly", priority="1.0")

	if not should_show_full_site():
		context.links = links
		return context

	# Core marketing pages
	static_pages = [
		("/rooms", "weekly", "0.9"),
		("/packages/honeymoon", "weekly", "0.9"),
		("/packages/family", "weekly", "0.9"),
		("/packages/corporate", "weekly", "0.9"),
		("/dining", "monthly", "0.8"),
		("/activities", "monthly", "0.8"),
		("/gallery", "monthly", "0.7"),
		("/about", "monthly", "0.5"),
		("/contact", "monthly", "0.5"),
		("/blog", "weekly", "0.8"),
		("/book", "weekly", "0.9"),
		("/privacy", "yearly", "0.3"),
		("/terms", "yearly", "0.3"),
	]
	for path, cf, pr in static_pages:
		_append(links, path, changefreq=cf, priority=pr)

	from dzion_resort.rooms.repository import get_published_rooms

	for room in get_published_rooms():
		_append(links, f"/rooms/{room['slug']}", changefreq="weekly", priority="0.85")

	_add_doctype_routes(links, "Dzion Blog Post", changefreq="monthly", priority="0.7")
	_add_doctype_routes(links, "Dzion Room Type", changefreq="monthly", priority="0.9")

	context.links = links
	return context
