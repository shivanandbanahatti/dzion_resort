import frappe

EMAIL_GROUP_TITLE = "Dzion Resort Website"


def _get_or_create_email_group():
	name = frappe.db.get_value("Email Group", {"title": EMAIL_GROUP_TITLE}, "name")
	if name:
		return name
	doc = frappe.get_doc({"doctype": "Email Group", "title": EMAIL_GROUP_TITLE})
	doc.insert(ignore_permissions=True)
	return doc.name


@frappe.whitelist(allow_guest=True)
def subscribe_newsletter(email: str | None = None):
	if not email or "@" not in email:
		frappe.throw("Invalid email address.")

	email = email.strip().lower()
	group = _get_or_create_email_group()

	exists = frappe.db.exists(
		"Email Group Member",
		{"email": email, "email_group": group},
	)
	if not exists:
		member = frappe.get_doc(
			{
				"doctype": "Email Group Member",
				"email": email,
				"email_group": group,
			}
		)
		member.insert(ignore_permissions=True)
		frappe.db.commit()

	return {"success": True}


@frappe.whitelist(allow_guest=True)
def get_resort_settings():
	from dzion_resort.dzion_resort.doctype.resort_settings.resort_settings import get_settings
	from dzion_resort.dzion_resort.doctype.resort_social_link.resort_social_link import (
		get_active_social_links,
	)

	settings = get_settings()
	return {
		"phone": settings.phone,
		"email": settings.email,
		"whatsapp": settings.whatsapp,
		"address": settings.address,
		"booking_url": settings.booking_url,
		"tagline": settings.tagline,
		"social_links": get_active_social_links(),
	}
