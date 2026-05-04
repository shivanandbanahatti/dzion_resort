import frappe


def has_app_permission() -> bool:
	"""Who may see the Dzion Resort tile on the Desk app screen."""
	if frappe.session.user == "Guest":
		return False
	# Any logged-in Desk user (System User)
	return bool(frappe.db.get_value("User", frappe.session.user, "user_type") == "System User")
