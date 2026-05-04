"""
JSON-LD builders for Dzion Resort (schema.org).

Used from Jinja via hooks; keep logic testable without Frappe request context where possible.
"""

from __future__ import annotations

from typing import Any

from dzion_resort.seo.meta_generator import PAGE_KEYS, SITE_URL, get_page_meta, resolve_route_key

# Approximate Madikeri, Coorg — replace with precise GPS from GBP when available
GEO_LAT = 12.4244
GEO_LNG = 75.7382


def _hotel_base(settings: Any) -> dict[str, Any]:
	"""Shared Hotel / Lodging fields from Resort Settings single Doc."""
	address = (getattr(settings, "address", None) or "").strip() or "Madikeri, Kodagu (Coorg), Karnataka, India"
	phone = (getattr(settings, "phone", None) or "").strip() or "+91-0000-000000"
	return {
		"@context": "https://schema.org",
		"@type": "Hotel",
		"name": "Dzion Resort Coorg",
		"url": SITE_URL,
		"description": (
			"3-star luxury boutique forest resort in Coorg (Kodagu), Karnataka — private pools, "
			"honeymoon packages, nature trails, coffee plantation views, birdwatching, mist & valley views."
		),
		"starRating": {"@type": "Rating", "ratingValue": "3"},
		"address": {
			"@type": "PostalAddress",
			"addressLocality": "Madikeri",
			"addressRegion": "Karnataka",
			"addressCountry": "IN",
			"streetAddress": address,
		},
		"geo": {"@type": "GeoCoordinates", "latitude": GEO_LAT, "longitude": GEO_LNG},
		"telephone": phone,
		"image": [
			f"{SITE_URL}/assets/dzion_resort/images/logo-white.svg",
			f"{SITE_URL}/assets/dzion_resort/images/video-poster.svg",
		],
		"amenityFeature": [
			{"@type": "LocationFeatureSpecification", "name": "Private pool", "value": True},
			{"@type": "LocationFeatureSpecification", "name": "WiFi", "value": True},
			{"@type": "LocationFeatureSpecification", "name": "Restaurant", "value": True},
			{"@type": "LocationFeatureSpecification", "name": "Nature trails", "value": True},
			{"@type": "LocationFeatureSpecification", "name": "Parking", "value": True},
		],
		"checkinTime": "14:00",
		"checkoutTime": "11:00",
		"priceRange": "₹₹₹",
	}


def build_lodging_business(settings: Any) -> dict[str, Any]:
	h = _hotel_base(settings)
	h["@type"] = "LodgingBusiness"
	return h


def build_hotel_schema(settings: Any) -> dict[str, Any]:
	return _hotel_base(settings)


def build_tourist_attraction(settings: Any) -> dict[str, Any]:
	return {
		"@context": "https://schema.org",
		"@type": "TouristAttraction",
		"name": "Experiences at Dzion Resort Coorg",
		"description": (
			"Forest immersion, nature trails, birdwatching, coffee plantation walks, mist & valley viewpoints "
			"near Madikeri, Coorg."
		),
		"url": f"{SITE_URL}/activities",
		"isLocatedIn": {
			"@type": "AdministrativeArea",
			"name": "Kodagu (Coorg), Karnataka, India",
		},
		"publicAccess": True,
	}


def build_faq_schema() -> dict[str, Any]:
	faqs: list[dict[str, Any]] = [
		{
			"q": "What is the best time to visit Coorg?",
			"a": "October to May is popular for clear views; June–September offers lush monsoon forests and mist—ideal if you enjoy rain and quieter trails.",
		},
		{
			"q": "How far is Coorg from Bangalore?",
			"a": "Madikeri is roughly 250–270 km by road (about 5–7 hours depending on route and traffic), often via Mysore or Hassan.",
		},
		{
			"q": "Do you have private pool villas?",
			"a": "Yes—select categories include private pool experiences; please confirm availability when booking as inventory is limited.",
		},
		{
			"q": "What is included in the honeymoon package?",
			"a": "Typical inclusions cover romantic room setup, curated meals or candlelight dinner options (as per package), and experiences—exact details are shared at booking.",
		},
		{
			"q": "Are pets allowed?",
			"a": "Pet policy varies by room category and season—contact reservations with breed/size details so we can confirm before you travel.",
		},
		{
			"q": "Can we get early check-in?",
			"a": "Early check-in is subject to availability on arrival; contact us in advance and we will try our best to accommodate.",
		},
		{
			"q": "What is the nearest airport and railway station?",
			"a": "Mangalore (IXE) and Kannur are common airports; Mysuru Junction is a major rail hub—drives from these points vary by route.",
		},
		{
			"q": "What adventure or nature activities do you offer?",
			"a": "We focus on guided nature walks, plantation trails, birdwatching, and local experiences—add-ons may be arranged seasonally.",
		},
		{
			"q": "What is your cancellation policy?",
			"a": "Cancellation terms depend on rate plan and season; your confirmation email and reservations team will state the applicable window and fees.",
		},
		{
			"q": "How do group or corporate bookings work?",
			"a": "Share dates, headcount, and agenda needs—our team will propose a package with rooms, meals, and meeting or team-building spaces.",
		},
	]
	return {
		"@context": "https://schema.org",
		"@type": "FAQPage",
		"mainEntity": [
			{
				"@type": "Question",
				"name": item["q"],
				"acceptedAnswer": {"@type": "Answer", "text": item["a"]},
			}
			for item in faqs
		],
	}


def build_breadcrumb_list(path: str, title: str | None = None) -> dict[str, Any]:
	"""Breadcrumb for inner pages; home is always first."""
	path = (path or "/").strip("/")
	items: list[dict[str, Any]] = [
		{
			"@type": "ListItem",
			"position": 1,
			"name": "Home",
			"item": f"{SITE_URL}/",
		}
	]
	if not path:
		return {
			"@context": "https://schema.org",
			"@type": "BreadcrumbList",
			"itemListElement": items,
		}
	parts = path.split("/")
	acc = ""
	pos = 2
	for i, segment in enumerate(parts):
		acc = f"{acc}/{segment}"
		name = title if (i == len(parts) - 1 and title) else segment.replace("-", " ").title()
		items.append(
			{
				"@type": "ListItem",
				"position": pos,
				"name": name,
				"item": f"{SITE_URL}{acc}",
			}
		)
		pos += 1
	return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def build_offer_for_package(package_key: str, settings: Any) -> dict[str, Any]:
	"""Product + Offer for package landing pages."""
	titles = {
		"honeymoon": "Honeymoon Package — Dzion Resort Coorg",
		"family": "Family Package — Dzion Resort Coorg",
		"corporate": "Corporate Retreat Package — Dzion Resort Coorg",
	}
	desc = {
		"honeymoon": "Romantic stays with curated experiences, dining, and private-pool options subject to availability.",
		"family": "Family-friendly stay with activities, nature trails, and kid-safe spaces—subject to availability.",
		"corporate": "Team offsites with meeting spaces, group dining, and itineraries for corporate groups.",
	}
	slug = f"/packages/{package_key}"
	meta = get_page_meta(f"package_{package_key}")
	return {
		"@context": "https://schema.org",
		"@type": "Product",
		"name": titles.get(package_key, "Dzion Resort Coorg Package"),
		"description": desc.get(package_key, "Resort package in Coorg."),
		"url": f"{SITE_URL}{slug}",
		"brand": {"@type": "Brand", "name": "Dzion Resort Coorg"},
		"offers": {
			"@type": "Offer",
			"url": f"{SITE_URL}{slug}",
			"availability": "https://schema.org/InStock",
			"priceCurrency": "INR",
			"priceValidUntil": "2027-12-31",
			"seller": {"@type": "Organization", "name": "Dzion Resort Coorg", "url": SITE_URL},
		},
	}


def get_json_ld_blocks(page_key: str | None, path: str | None, settings: Any) -> list[dict[str, Any]]:
	"""
	Return list of JSON-LD objects to emit for the current page.

	``page_key`` is from meta_generator.resolve_route_key; if None, derived from ``path``.
	"""
	key = page_key or resolve_route_key(path) or "home"
	p = path or "/"
	p = p.strip() or "/"
	blocks: list[dict[str, Any]] = []

	if key == "home":
		blocks.append(build_hotel_schema(settings))
		blocks.append(build_lodging_business(settings))
		blocks.append(build_faq_schema())
	elif key == "activities":
		blocks.append(build_tourist_attraction(settings))
		blocks.append(build_breadcrumb_list(p.strip("/"), "Activities & Experiences"))
		blocks.append(build_faq_schema())
	elif key in ("package_honeymoon", "package_family", "package_corporate"):
		pkg = key.replace("package_", "")
		pmeta = get_page_meta(key)
		blocks.append(build_offer_for_package(pkg, settings))
		blocks.append(build_breadcrumb_list(p.strip("/"), pmeta.get("title")))
	else:
		# Inner pages: breadcrumbs (FAQ JSON-LD only on home to avoid duplicate FAQPage sitewide)
		ptitle = get_page_meta(key).get("title") if key in PAGE_KEYS else None
		blocks.append(build_breadcrumb_list(p.strip("/"), ptitle))

	return blocks


# Jinja-friendly hook (single entry)
def get_json_ld_for_page(page_key: str | None = None, path: str | None = None) -> list[dict[str, Any]]:
	"""Never raise — a template error here would 500 the entire site."""
	import frappe

	try:
		try:
			settings = frappe.get_single("Resort Settings")
		except Exception:
			settings = frappe._dict()
		return get_json_ld_blocks(page_key, path, settings)
	except Exception:
		frappe.logger().error("get_json_ld_for_page failed", exc_info=True)
		return []
