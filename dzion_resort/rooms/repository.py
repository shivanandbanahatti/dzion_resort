"""Website room data — always sourced from Desk (Dzion Room Type) with catalog fallback."""

from __future__ import annotations

import frappe

from dzion_resort.dzion_resort.doctype.dzion_room_type.dzion_room_type import get_public_room_dict

DOCTYPE = "Dzion Room Type"


def get_published_rooms() -> list[dict]:
	if not frappe.db.exists("DocType", DOCTYPE):
		return _catalog_fallback()
	rows = frappe.get_all(
		DOCTYPE,
		filters={"published": 1},
		fields=["name"],
		order_by="sort_order asc, modified desc",
	)
	if not rows:
		return _catalog_fallback()
	return [get_public_room_dict(row.name) for row in rows]


def get_room_by_slug(slug: str) -> dict | None:
	slug = (slug or "").strip().lower()
	if not slug:
		return None
	if frappe.db.exists("DocType", DOCTYPE):
		name = frappe.db.get_value(DOCTYPE, {"slug": slug, "published": 1})
		if not name:
			name = frappe.db.get_value(DOCTYPE, {"route": f"rooms/{slug}", "published": 1})
		if name:
			return get_public_room_dict(name)
	return _catalog_room_by_slug(slug)


def get_room_categories(rooms: list[dict] | None = None) -> list[str]:
	rooms = rooms or get_published_rooms()
	seen: list[str] = []
	for room in rooms:
		cat = room.get("category")
		if cat and cat not in seen:
			seen.append(cat)
	return seen


def _catalog_fallback():
	from dzion_resort.rooms.catalog import get_all_rooms

	return get_all_rooms()


def _catalog_room_by_slug(slug: str):
	from dzion_resort.rooms.catalog import get_room_by_slug as catalog_lookup

	return catalog_lookup(slug)
