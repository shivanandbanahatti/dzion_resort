"""Seed Dzion Room Type records from built-in catalog (one-time migration)."""

import os

import frappe


def execute():
	if not frappe.db.exists("DocType", "Dzion Room Type"):
		return

	frappe.flags.in_patch = True
	from dzion_resort.rooms.catalog import ROOM_CATALOG

	for room in ROOM_CATALOG:
		slug = room["slug"]
		existing = _find_existing_room(room)
		if existing:
			doc = frappe.get_doc("Dzion Room Type", existing)
		else:
			doc = frappe.new_doc("Dzion Room Type")
			doc.title = room["title"]

		doc.slug = slug
		doc.route = room["route"]
		doc.published = 1
		doc.room_category = room.get("category") or "Room"
		doc.capacity = room.get("capacity")
		doc.sort_order = room.get("sort_order") or 0
		doc.tagline = room.get("tagline") or ""
		desc = room.get("description") or ""
		doc.description = f"<p>{desc}</p>"

		doc.set("highlights", [])
		for h in room.get("highlights") or []:
			doc.append("highlights", {"highlight": h})

		doc.save(ignore_permissions=True)

		hero_path = _public_file_path(room["folder"], room["hero"])
		if hero_path and os.path.isfile(hero_path) and not doc.hero_image:
			doc.hero_image = _attach_file_return_url(hero_path, doc.name)

		if not doc.gallery:
			doc.set("gallery", [])
			folder_path = os.path.join(
				frappe.get_app_path("dzion_resort"), "public", "images", room["folder"]
			)
			if os.path.isdir(folder_path):
				files = sorted(
					f for f in os.listdir(folder_path) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
				)
				for idx, fname in enumerate(files[:12]):
					fpath = os.path.join(folder_path, fname)
					file_url = _attach_file_return_url(fpath, doc.name)
					if file_url:
						doc.append(
							"gallery",
							{"image": file_url, "caption": room["title"], "sort_order": idx},
						)

		doc.save(ignore_permissions=True)

	frappe.db.commit()
	frappe.flags.in_patch = False


def _find_existing_room(room: dict) -> str | None:
	"""Match by slug, route, or title — records may pre-exist without slug."""
	for filters in (
		{"slug": room["slug"]},
		{"route": room["route"]},
		{"title": room["title"]},
	):
		name = frappe.db.get_value("Dzion Room Type", filters)
		if name:
			return name
	return None


def _public_file_path(folder: str, filename: str) -> str:
	return os.path.join(frappe.get_app_path("dzion_resort"), "public", "images", folder, filename)


def _attach_file_return_url(filepath: str, doc_name: str) -> str | None:
	fname = os.path.basename(filepath)
	existing = frappe.db.get_value(
		"File", {"file_name": fname, "attached_to_name": doc_name, "attached_to_doctype": "Dzion Room Type"}
	)
	if existing:
		return frappe.db.get_value("File", existing, "file_url")

	with open(filepath, "rb") as handle:
		file_doc = frappe.get_doc(
			{
				"doctype": "File",
				"file_name": fname,
				"attached_to_doctype": "Dzion Room Type",
				"attached_to_name": doc_name,
				"is_private": 0,
				"content": handle.read(),
			}
		)
		file_doc.save(ignore_permissions=True)
		return file_doc.file_url
