"""Seed Resort Settings contact fields and default social links (idempotent)."""

import frappe

CONTACT_DEFAULTS = {
	"phone": "+91 98454 80839",
	"whatsapp": "9845480839",
	"email": "reservations@dzionresortcoorg.com",
	"booking_email": "reservations@dzionresortcoorg.com",
	"address": "Dzion Resort Coorg, Madikeri, Kodagu (Coorg), Karnataka 571201, India",
	"google_maps_url": "https://maps.google.com/?q=Dzion+Resort+Coorg+Madikeri",
}

SOCIAL_LINKS = [
	{
		"platform": "Instagram",
		"display_label": "Instagram",
		"url": "https://www.instagram.com/dzionresortcoorg/",
		"sort_order": 1,
	},
	{
		"platform": "Facebook",
		"display_label": "Facebook",
		"url": "https://www.facebook.com/dzionresortcoorg",
		"sort_order": 2,
	},
	{
		"platform": "X (Twitter)",
		"display_label": "X",
		"url": "https://x.com/DzionResort",
		"sort_order": 3,
	},
]


def execute():
	if not frappe.db.exists("DocType", "Resort Settings"):
		return

	settings = frappe.get_single("Resort Settings")
	changed = False
	for field, value in CONTACT_DEFAULTS.items():
		if not (settings.get(field) or "").strip():
			settings.set(field, value)
			changed = True
	if changed:
		settings.flags.ignore_permissions = True
		settings.save()

	if not frappe.db.exists("DocType", "Resort Social Link"):
		return

	existing = frappe.db.count("Resort Social Link")
	if existing:
		return

	for row in SOCIAL_LINKS:
		doc = frappe.new_doc("Resort Social Link")
		doc.update(row)
		doc.is_active = 1
		doc.flags.ignore_permissions = True
		doc.insert()

	frappe.db.commit()
