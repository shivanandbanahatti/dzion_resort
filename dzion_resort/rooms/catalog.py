"""Dzion Resort room catalog — synced with public/images/* folders."""

from __future__ import annotations

import os
from urllib.parse import quote

import frappe

IMAGE_BASE = "/assets/dzion_resort/images"

ROOM_CATALOG: list[dict] = [
	{
		"slug": "suite-with-private-pool",
		"title": "Suite with Private Pool",
		"folder": "Suite with private pool",
		"hero": "Suite_with_pool_01.jpeg",
		"route": "rooms/suite-with-private-pool",
		"category": "Suite",
		"capacity": 2,
		"sort_order": 1,
		"tagline": "Your own pool, wrapped in rainforest silence.",
		"description": (
			"A spacious suite designed for couples and special celebrations — "
			"private plunge pool, estate views, and refined interiors that open to Coorg's green canopy."
		),
		"highlights": ["Private pool", "King bed", "Outdoor sit-out", "Rainforest views", "In-room dining"],
	},
	{
		"slug": "estate-view-villa-loft",
		"title": "Estate View Villa with Loft",
		"folder": "Estate view villa with loft",
		"hero": "Estate_View_01.jpeg",
		"route": "rooms/estate-view-villa-loft",
		"category": "Villa",
		"capacity": 5,
		"sort_order": 2,
		"tagline": "Lofted living above the coffee estates.",
		"description": (
			"Multi-level villa with sweeping estate panoramas — ideal for families and long stays, "
			"with generous living space, loft bedroom, and quiet corners to watch the mist roll in."
		),
		"highlights": ["Loft bedroom", "Estate views", "Living area", "Family-friendly", "Private balcony"],
	},
	{
		"slug": "turf-view-cottages",
		"title": "Turf View Cottages",
		"folder": "Turf View Cottages",
		"hero": "TVC-01.jpeg",
		"route": "rooms/turf-view-cottages",
		"category": "Cottage",
		"capacity": 3,
		"sort_order": 3,
		"tagline": "Standalone cottages facing open greens.",
		"description": (
			"Independent cottages set along manicured turf and native planting — "
			"private, airy, and perfect for guests who want nature at the doorstep."
		),
		"highlights": ["Private cottage", "Garden views", "Sit-out deck", "Couples or small families"],
	},
	{
		"slug": "couple-cottages",
		"title": "Couple Cottages",
		"folder": "Couple Cottages",
		"hero": "CC-01.jpeg",
		"route": "rooms/couple-cottages",
		"category": "Cottage",
		"capacity": 2,
		"sort_order": 4,
		"tagline": "Intimate cottages crafted for two.",
		"description": (
			"Secluded cottages tuned for honeymoons and romantic escapes — "
			"warm lighting, plush bedding, and the hush of the hills just outside your door."
		),
		"highlights": ["Honeymoon favourite", "Queen / king bed", "Private entrance", "Forest ambience"],
	},
	{
		"slug": "premium-deluxe-room",
		"title": "Premium Deluxe Room",
		"folder": "Premium Deluxe Room",
		"hero": "PDR-01.jpeg",
		"route": "rooms/premium-deluxe-room",
		"category": "Room",
		"capacity": 3,
		"sort_order": 5,
		"tagline": "Elevated comfort with estate outlooks.",
		"description": (
			"Thoughtfully appointed deluxe rooms blending contemporary comfort with Coorg's calm — "
			"ideal for couples or small families seeking value without compromise."
		),
		"highlights": ["Premium bedding", "Work desk", "Valley / estate view", "Rain shower"],
	},
	{
		"slug": "superior-family-rooms",
		"title": "Superior Family Rooms",
		"folder": "Superior family rooms",
		"hero": "SFR-01.jpeg",
		"route": "rooms/superior-family-rooms",
		"category": "Room",
		"capacity": 4,
		"sort_order": 6,
		"tagline": "Space for everyone to unwind together.",
		"description": (
			"Generous family rooms with flexible sleeping arrangements — "
			"close to resort amenities and designed for multi-generational holidays in Coorg."
		),
		"highlights": ["Family layout", "Extra bedding", "Resort proximity", "Kid-friendly"],
	},
	{
		"slug": "dormitory",
		"title": "Dormitory",
		"folder": "Dormitory",
		"hero": "Dormitory_01.jpeg",
		"route": "rooms/dormitory",
		"category": "Dormitory",
		"capacity": 8,
		"sort_order": 7,
		"tagline": "Comfortable shared stays for groups & retreats.",
		"description": (
			"Clean, well-managed dormitory accommodation for student groups, trekkers, and budget-conscious travellers — "
			"with access to all resort facilities and the same Coorg setting."
		),
		"highlights": ["Group stays", "Shared accommodation", "Locker storage", "Budget-friendly"],
	},
]


def image_url(folder: str, filename: str) -> str:
	segment = quote(f"{IMAGE_BASE}/{folder}/{filename}", safe="/")
	return segment


def _list_images(folder: str) -> list[str]:
	app_path = frappe.get_app_path("dzion_resort", "public", "images", folder)
	if not os.path.isdir(app_path):
		return []
	files = [
		f
		for f in os.listdir(app_path)
		if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
	]
	files.sort()
	return [image_url(folder, f) for f in files]


def enrich_room(room: dict) -> dict:
	out = dict(room)
	folder = out["folder"]
	out["hero_image"] = image_url(folder, out["hero"])
	out["gallery"] = _list_images(folder)
	if out["hero_image"] not in out["gallery"]:
		out["gallery"] = [out["hero_image"], *out["gallery"]]
	return out


def get_all_rooms() -> list[dict]:
	return [enrich_room(r) for r in sorted(ROOM_CATALOG, key=lambda x: x["sort_order"])]


def get_room_by_slug(slug: str) -> dict | None:
	for room in ROOM_CATALOG:
		if room["slug"] == slug:
			return enrich_room(room)
	return None


def seed_room_doctypes():
	"""Create or update Dzion Room Type records from catalog (Desk CMS)."""
	if not frappe.db.exists("DocType", "Dzion Room Type"):
		return
	for room in get_all_rooms():
		name = room["title"]
		if frappe.db.exists("Dzion Room Type", name):
			doc = frappe.get_doc("Dzion Room Type", name)
		else:
			doc = frappe.new_doc("Dzion Room Type")
			doc.title = name
		doc.route = room["route"]
		doc.published = 1
		doc.capacity = room["capacity"]
		doc.description = f"<p><strong>{room['tagline']}</strong></p><p>{room['description']}</p>"
		doc.save(ignore_permissions=True)
	frappe.db.commit()
