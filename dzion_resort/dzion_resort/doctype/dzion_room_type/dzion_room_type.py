import re

import frappe
from frappe.model.document import Document
from frappe.utils import get_url
from frappe.website.utils import clear_cache


class DzionRoomType(Document):
	def validate(self):
		self._normalize_slug_and_route()
		self._ensure_gallery_sort()

	def on_update(self):
		clear_cache()

	def _normalize_slug_and_route(self):
		if not self.slug and self.title:
			self.slug = _slugify(self.title)
		elif self.slug:
			self.slug = _slugify(self.slug)

		if self.slug and not self.route:
			self.route = f"rooms/{self.slug}"
		elif self.route:
			self.route = self.route.strip().strip("/")

	def _ensure_gallery_sort(self):
		for idx, row in enumerate(self.gallery or []):
			if row.sort_order is None:
				row.sort_order = idx


def _slugify(value: str) -> str:
	s = re.sub(r"[^\w\s-]", "", value.lower())
	return re.sub(r"[-\s]+", "-", s).strip("-")


def get_public_room_dict(doc) -> dict:
	"""Serialize a room document for website templates."""
	if isinstance(doc, str):
		doc = frappe.get_doc("Dzion Room Type", doc)

	highlights = [row.highlight for row in (doc.highlights or []) if row.highlight]
	gallery = []
	for row in sorted(doc.gallery or [], key=lambda r: r.sort_order or 0):
		if row.image:
			gallery.append(get_url(row.image))

	hero = get_url(doc.hero_image) if doc.hero_image else ""
	if hero and hero not in gallery:
		gallery = [hero, *gallery]
	elif hero:
		gallery = gallery or [hero]

	return {
		"name": doc.name,
		"slug": doc.slug,
		"title": doc.title,
		"route": doc.route,
		"category": doc.room_category or "Room",
		"capacity": doc.capacity,
		"sort_order": doc.sort_order or 0,
		"tagline": doc.tagline or "",
		"description_html": doc.description or "",
		"description": _strip_html(doc.description or ""),
		"highlights": highlights,
		"hero_image": hero,
		"gallery": gallery,
		"djubo_room_type_id": doc.djubo_room_type_id,
		"djubo_rate_from": doc.djubo_rate_from,
		"djubo_availability": doc.djubo_availability,
		"published": doc.published,
	}


def _strip_html(html: str) -> str:
	return re.sub(r"<[^>]+>", "", html or "").strip()


def get_context(context):
	"""Website context for /rooms/<slug> web view pages."""
	from dzion_resort.www.www_context import enrich_context

	doc = context.doc
	context.room = get_public_room_dict(doc)
	enrich_context(context, page_key=f"room_{doc.slug}")
	context.body_extra_class = "dzion-body--site"
	context.title = f"{doc.title} | Dzion Resort Coorg"
