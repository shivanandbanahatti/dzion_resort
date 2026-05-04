import frappe
from frappe.model.document import Document

PLATFORM_ICONS = {
	"Instagram": "fa-brands fa-instagram",
	"Facebook": "fa-brands fa-facebook-f",
	"YouTube": "fa-brands fa-youtube",
	"X (Twitter)": "fa-brands fa-x-twitter",
	"LinkedIn": "fa-brands fa-linkedin-in",
	"TikTok": "fa-brands fa-tiktok",
	"WhatsApp Channel": "fa-brands fa-whatsapp",
	"TripAdvisor": "fa-brands fa-tripadvisor",
	"Google My Business": "fa-solid fa-location-dot",
	"Pinterest": "fa-brands fa-pinterest-p",
	"Custom": "fa-solid fa-arrow-up-right-from-square",
}


class ResortSocialLink(Document):
	def before_save(self):
		if not self.icon_class and self.platform:
			self.icon_class = PLATFORM_ICONS.get(self.platform, "fa-solid fa-link")


def get_active_social_links():
	return frappe.get_all(
		"Resort Social Link",
		filters={"is_active": 1},
		fields=["platform", "display_label", "url", "icon_class", "sort_order"],
		order_by="sort_order asc",
	)
