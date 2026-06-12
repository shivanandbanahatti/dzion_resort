import frappe


def execute():
	if frappe.db.exists("Role", "Resort Manager"):
		return
	frappe.get_doc(
		{
			"doctype": "Role",
			"role_name": "Resort Manager",
			"desk_access": 1,
		}
	).insert(ignore_permissions=True)
