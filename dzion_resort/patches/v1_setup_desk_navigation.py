"""Ensure Dzion Resort Desk sidebar shows CMS links (Frappe v16 Workspace Sidebar)."""

import frappe


SIDEBAR_ITEMS = [
	{"label": "Home", "link_to": "Dzion Resort", "link_type": "Workspace", "icon": "home", "idx": 0},
	{"label": "Resort Settings", "link_to": "Resort Settings", "link_type": "DocType", "icon": "settings", "idx": 1},
	{"label": "Resort Rooms", "link_to": "Dzion Room Type", "link_type": "DocType", "icon": "hotel", "idx": 2},
	{"label": "Social Links", "link_to": "Resort Social Link", "link_type": "DocType", "icon": "share-2", "idx": 3},
	{"label": "Blog Posts", "link_to": "Dzion Blog Post", "link_type": "DocType", "icon": "notebook-pen", "idx": 4},
]


def execute():
	if not frappe.db.exists("DocType", "Workspace Sidebar"):
		return

	_ensure_sidebar_items()
	_ensure_desktop_icon()
	frappe.db.commit()


def _ensure_sidebar_items():
	name = "Dzion Resort"
	if frappe.db.exists("Workspace Sidebar", name):
		sidebar = frappe.get_doc("Workspace Sidebar", name)
	else:
		sidebar = frappe.new_doc("Workspace Sidebar")
		sidebar.title = name
		sidebar.name = name
		sidebar.app = "dzion_resort"
		sidebar.module = "Dzion Resort"
		sidebar.header_icon = "building"
		sidebar.standard = 1

	sidebar.set("items", [])
	for row in SIDEBAR_ITEMS:
		sidebar.append(
			"items",
			{
				"type": "Link",
				"label": row["label"],
				"link_to": row["link_to"],
				"link_type": row["link_type"],
				"icon": row["icon"],
				"idx": row["idx"],
				"child": 0,
				"collapsible": 1,
				"indent": 0,
				"keep_closed": 0,
				"show_arrow": 0,
			},
		)

	sidebar.flags.ignore_permissions = True
	sidebar.save()


def _ensure_desktop_icon():
	if not frappe.db.exists("DocType", "Desktop Icon"):
		return

	name = "Dzion Resort"
	if frappe.db.exists("Desktop Icon", name):
		icon = frappe.get_doc("Desktop Icon", name)
	else:
		icon = frappe.new_doc("Desktop Icon")
		icon.label = name
		icon.name = name

	icon.app = "dzion_resort"
	icon.icon_type = "App"
	icon.link_type = "Workspace Sidebar"
	icon.link_to = "Dzion Resort"
	icon.logo_url = "/assets/dzion_resort/images/dzion-desk-icon.svg"
	icon.standard = 1
	icon.hidden = 0
	icon.flags.ignore_permissions = True
	icon.save()
