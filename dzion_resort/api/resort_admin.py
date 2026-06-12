"""Whitelisted Desk / API actions for resort managers."""

import frappe

from dzion_resort.integrations.djubo.sync import sync_all_rooms


@frappe.whitelist()
def sync_djubo_rooms():
	frappe.only_for(("System Manager", "Website Manager", "Resort Manager"))
	return sync_all_rooms()
