"""
Image SEO rules for File attachments.

- Prefer ``description`` on File as alt-text for public images.
- Prefer file names matching ``dzion-resort-coorg-<descriptor>.jpg`` (normalized slug).
"""

from __future__ import annotations

import re

import frappe
from frappe.model.document import Document
from frappe.utils import cstr

ALT_SUFFIX = "at Dzion Resort Coorg"
NAME_PATTERN = re.compile(r"^dzion-resort-coorg-[a-z0-9\-]+\.(jpg|jpeg|png|webp|gif|svg)$", re.I)
IMAGE_EXT = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg")


def _is_public_image(doc: Document) -> bool:
	url = (doc.file_url or "").lower()
	if not url or doc.is_folder:
		return False
	if not any(url.endswith(ext) for ext in IMAGE_EXT):
		return False
	# Site public files and app assets we care about
	return "/files/" in url or "/assets/dzion_resort/" in url


def validate_file_image_seo(doc: Document, method: str | None = None) -> None:
	"""Hook: File validate — soft validation with messages (does not block save in v1)."""
	if frappe.flags.in_install or frappe.flags.in_patch:
		return
	if not _is_public_image(doc):
		return
	name = cstr(doc.file_name or "")
	desc = cstr(getattr(doc, "description", None) or "").strip()

	if desc and ALT_SUFFIX.lower() not in desc.lower():
		frappe.msgprint(
			frappe._(
				"For SEO, image description (alt text) should usually end with “{0}”."
			).format(ALT_SUFFIX),
			title="Image SEO",
			indicator="orange",
		)
	if name and not NAME_PATTERN.match(name):
		frappe.msgprint(
			frappe._(
				"For SEO, prefer file names like dzion-resort-coorg-pool-villa-evening.jpg"
			),
			title="Image SEO",
			indicator="orange",
		)


def bulk_suggest_renames_and_alts(limit: int = 500) -> list[dict]:
	"""
	Bulk helper (run via bench console): suggest ``description`` + normalized file_name for existing Files.

	Returns a list of dicts; does not write unless you apply manually or extend this function.
	"""
	out: list[dict] = []
	rows = frappe.get_all(
		"File",
		fields=["name", "file_name", "file_url", "description", "is_folder"],
		filters={"is_folder": 0},
		limit_page_length=limit,
	)
	for row in rows:
		doc = frappe.get_doc("File", row.name)
		if not _is_public_image(doc):
			continue
		base = (doc.file_name or "image").rsplit(".", 1)[0].lower()
		base = re.sub(r"[^a-z0-9]+", "-", base).strip("-") or "image"
		suggested_name = f"dzion-resort-coorg-{base}.{doc.file_name.rsplit('.', 1)[-1].lower()}"
		suggested_alt = f"{base.replace('-', ' ').title()} {ALT_SUFFIX}"
		out.append(
			{
				"name": doc.name,
				"current_file_name": doc.file_name,
				"suggested_file_name": suggested_name,
				"suggested_description": suggested_alt,
			}
		)
	return out
