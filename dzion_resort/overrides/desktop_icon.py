import frappe


class DesktopIconAppPermissionFix:
	"""Frappe core assumes every installed app defines ``add_to_apps_screen``; many apps do not."""

	def check_app_permission(self):
		for a in frappe.get_installed_apps():
			hooks = frappe.get_hooks(app_name=a)
			titles = hooks.get("app_title") or []
			app_title = titles[0] if titles else None
			if app_title == self.label or self.app == a:
				add_to_apps = hooks.get("add_to_apps_screen") or []
				if not add_to_apps:
					return True
				permission_method = add_to_apps[0].get("has_permission", None)
				if permission_method:
					return frappe.call(permission_method)
				return True
