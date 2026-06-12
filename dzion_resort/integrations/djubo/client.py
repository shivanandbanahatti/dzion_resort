"""Djubo REST API client — configure credentials in Resort Settings."""

from __future__ import annotations

import frappe
import requests


class DjuboAPIError(Exception):
	pass


class DjuboClient:
	def __init__(self, settings=None):
		settings = settings or frappe.get_single("Resort Settings")
		self.base_url = (settings.djubo_api_base_url or "https://api.djubo.com/v1").rstrip("/")
		self.property_id = settings.djubo_property_id
		self.token = settings.get_password("djubo_api_token") if settings.djubo_api_token else None

	def _headers(self):
		if not self.token:
			raise DjuboAPIError("Djubo API token is not configured in Resort Settings.")
		return {
			"Authorization": f"Bearer {self.token}",
			"Content-Type": "application/json",
			"Accept": "application/json",
		}

	def get_inventory(self, check_in: str | None = None, check_out: str | None = None) -> dict:
		"""Fetch room inventory / rates. Djubo endpoint shape may vary per account — normalize in sync."""
		params = {"property_id": self.property_id}
		if check_in:
			params["check_in"] = check_in
		if check_out:
			params["check_out"] = check_out
		return self._get("inventory", params=params)

	def get_room_types(self) -> list[dict]:
		"""List room types from Djubo for mapping."""
		data = self._get("room-types", params={"property_id": self.property_id})
		if isinstance(data, list):
			return data
		return data.get("room_types") or data.get("rooms") or []

	def _get(self, path: str, params: dict | None = None) -> dict | list:
		url = f"{self.base_url}/{path.lstrip('/')}"
		try:
			resp = requests.get(url, headers=self._headers(), params=params or {}, timeout=30)
		except requests.RequestException as exc:
			raise DjuboAPIError(str(exc)) from exc
		if resp.status_code >= 400:
			raise DjuboAPIError(f"Djubo API {resp.status_code}: {resp.text[:500]}")
		return resp.json()
