"""Sync Djubo room rates & availability into Dzion Room Type records."""

from __future__ import annotations

import frappe
from frappe.utils import now_datetime

from dzion_resort.integrations.djubo.client import DjuboAPIError, DjuboClient


def sync_all_rooms() -> dict:
	"""Pull Djubo inventory and update mapped room types. Returns summary dict."""
	settings = frappe.get_single("Resort Settings")
	if not settings.djubo_sync_enabled:
		return {"ok": False, "message": "Djubo sync is disabled in Resort Settings."}
	if not settings.djubo_property_id:
		return {"ok": False, "message": "Djubo Property ID is not configured."}

	try:
		client = DjuboClient(settings)
		inventory = _normalize_inventory(client)
	except DjuboAPIError as exc:
		frappe.log_error(title="Djubo Sync Failed", message=frappe.get_traceback())
		return {"ok": False, "message": str(exc)}

	updated = 0
	for item in inventory:
		room_id = str(item.get("room_type_id") or item.get("id") or "")
		if not room_id:
			continue
		name = frappe.db.get_value("Dzion Room Type", {"djubo_room_type_id": room_id})
		if not name:
			continue
		doc = frappe.get_doc("Dzion Room Type", name)
		doc.djubo_rate_from = item.get("rate") or item.get("rate_from") or doc.djubo_rate_from
		doc.djubo_availability = item.get("available") or item.get("availability") or doc.djubo_availability
		doc.djubo_last_synced = now_datetime()
		doc.flags.ignore_validate = True
		doc.save(ignore_permissions=True)
		updated += 1

	settings.djubo_last_sync = now_datetime()
	settings.flags.ignore_permissions = True
	settings.save()

	frappe.db.commit()
	return {"ok": True, "updated": updated, "message": f"Synced {updated} room type(s) from Djubo."}


def _normalize_inventory(client: DjuboClient) -> list[dict]:
	"""Map Djubo API response to a flat list of room inventory dicts."""
	try:
		raw = client.get_inventory()
	except DjuboAPIError:
		raw = {"rooms": client.get_room_types()}

	if isinstance(raw, list):
		return raw

	rooms = raw.get("rooms") or raw.get("room_types") or raw.get("inventory") or []
	if isinstance(rooms, dict):
		return [{"room_type_id": k, **(v if isinstance(v, dict) else {})} for k, v in rooms.items()]
	return rooms


def scheduled_sync():
	if frappe.db.get_single_value("Resort Settings", "djubo_sync_enabled"):
		sync_all_rooms()
