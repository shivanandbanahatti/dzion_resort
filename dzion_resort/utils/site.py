"""Site environment helpers — production vs staging, launch gate."""

from __future__ import annotations

import frappe

STAGING_HOST = "staging.dzionresortcoorg.com"

# Paths always reachable on production before full launch.
PRELAUNCH_PUBLIC_PATHS = frozenset({
	"",
	"index",
	"dzion",
	"robots.txt",
	"sitemap.xml",
	"api",
	"login",
	"assets",
})

# Marketing routes gated until launch (production only).
GATED_MARKETING_PREFIXES = (
	"rooms",
	"packages",
	"dining",
	"activities",
	"gallery",
	"about",
	"contact",
	"blog",
	"book",
	"privacy",
	"terms",
)


def request_host() -> str:
	req = getattr(frappe.local, "request", None)
	if not req:
		return ""
	return (req.host or "").split(":")[0].lower()


def is_staging_site() -> bool:
	host = request_host()
	if host == STAGING_HOST:
		return True
	try:
		return (frappe.local.site or "").startswith("staging.")
	except Exception:
		return False


def is_site_launched() -> bool:
	if is_staging_site():
		return True
	try:
		return bool(frappe.db.get_single_value("Resort Settings", "site_launched"))
	except Exception:
		return False


def should_show_full_site() -> bool:
	return is_staging_site() or is_site_launched()


def is_gated_marketing_path(path: str | None = None) -> bool:
	raw = (path if path is not None else (getattr(frappe.local, "request", None) and frappe.request.path) or "")
	normalized = raw.strip("/").lower()
	if not normalized:
		return False
	head = normalized.split("/")[0]
	return head in GATED_MARKETING_PREFIXES or any(
		normalized == p or normalized.startswith(f"{p}/") for p in GATED_MARKETING_PREFIXES
	)


def is_prelaunch_public_path(path: str | None = None) -> bool:
	raw = (path if path is not None else (getattr(frappe.local, "request", None) and frappe.request.path) or "")
	normalized = raw.strip("/").lower()
	if not normalized:
		return True
	head = normalized.split("/")[0]
	if head in PRELAUNCH_PUBLIC_PATHS:
		return True
	if normalized.startswith("api/"):
		return True
	return False


def booking_href(settings=None) -> str:
	"""Primary Book Now destination."""
	if settings is None:
		settings = frappe.get_single("Resort Settings")
	provider = (settings.get("booking_provider") or "").strip()
	embed = (settings.get("booking_embed_script") or "").strip()
	url = (settings.get("booking_url") or "").strip()
	if provider and embed and should_show_full_site():
		return "/book"
	if url:
		return url
	return "/book" if should_show_full_site() else "#"
