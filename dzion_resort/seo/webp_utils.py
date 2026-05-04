"""WebP helpers for picture elements and asset URLs."""

from __future__ import annotations

import os

import frappe


def browser_accepts_webp() -> bool:
	"""True when client sends Accept: image/webp (use in Jinja / controllers)."""
	try:
		accept = frappe.get_request_header("Accept") or ""
	except Exception:
		accept = ""
	return "image/webp" in accept


def webp_url_for_path(public_path: str | None) -> str:
	"""
	Return a .webp URL for the same basename when a matching file exists under sites/*/public.

	``public_path`` is a URL path like ``/files/foo.jpg`` or ``/assets/dzion_resort/x.png``.
	If no webp sibling exists, returns the original path.
	"""
	if not public_path or not browser_accepts_webp():
		return public_path or ""
	p = public_path.strip()
	if not p.startswith("/"):
		return p
	base, ext = os.path.splitext(p)
	if ext.lower() not in (".jpg", ".jpeg", ".png"):
		return p
	webp_path = base + ".webp"
	try:
		parts = [x for x in webp_path.strip("/").split("/") if x]
		full = frappe.get_site_path("public", *parts)
	except Exception:
		return p
	if os.path.isfile(full):
		return webp_path
	return p
