import re

import frappe
from frappe.model.document import Document


class ResortSettings(Document):
	def validate(self):
		if self.meta_description and len(self.meta_description) > 160:
			frappe.throw("Meta Description must be 160 characters or less.")

		if self.whatsapp:
			self.whatsapp = re.sub(r"[^\d]", "", self.whatsapp)


def get_settings():
	"""Helper used in web templates and API."""
	return frappe.get_single("Resort Settings")
