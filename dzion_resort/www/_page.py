"""Shared helpers for www page controllers."""

from __future__ import annotations

import frappe

from dzion_resort.www.www_context import enrich_context


def init_page(context, page_key: str):
	enrich_context(context, page_key=page_key)
	if not context.show_coming_soon:
		context.body_extra_class = "dzion-body--site"


def published_rooms():
	if not frappe.db.exists("DocType", "Dzion Room Type"):
		return []
	try:
		return frappe.get_all(
			"Dzion Room Type",
			filters={"published": 1},
			fields=["name", "title", "route", "description", "capacity"],
			order_by="modified desc",
		)
	except Exception:
		return []


def published_blog_posts(limit=12):
	if not frappe.db.exists("DocType", "Dzion Blog Post"):
		return []
	try:
		return frappe.get_all(
			"Dzion Blog Post",
			filters={"published": 1},
			fields=["name", "title", "route", "meta_description", "modified"],
			order_by="modified desc",
			limit=limit,
		)
	except Exception:
		return []
