import frappe

from dzion_resort.www._page import init_page

no_cache = 1

PACKAGE_TITLES = {
	"honeymoon": "Honeymoon in Coorg",
	"family": "Family Retreat",
	"corporate": "Corporate & Group Retreats",
}


def get_context(context):
	pkg = (frappe.form_dict.name or "").strip().lower()
	if pkg not in PACKAGE_TITLES:
		frappe.throw("Page not found", frappe.DoesNotExistError)

	init_page(context, f"packages_{pkg}")
	context.package_key = pkg
	context.package_title = PACKAGE_TITLES[pkg]
	context.title = f"{context.package_title} | Dzion Resort Coorg"
	context.package_intro = _default_intro(pkg)


def _default_intro(pkg: str) -> str:
	defaults = {
		"honeymoon": "Romantic escapes with private moments, curated dining, and Coorg's mist as your backdrop.",
		"family": "Multi-generational stays with spacious villas, nature activities, and flexible dining.",
		"corporate": "Offsites and team retreats with meeting spaces, curated itineraries, and estate dining.",
	}
	return defaults.get(pkg, "")
