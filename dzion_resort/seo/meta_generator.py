"""
On-page SEO: titles, descriptions, keywords, Open Graph, Twitter, canonical.

Use from www/*.py controllers: merge ``get_page_meta(key)`` into ``context``
or set ``frappe.flags.page_meta`` for shared templates.

Usage examples
--------------
# In a Frappe www controller (e.g. www/rooms.py):
    from dzion_resort.seo.meta_generator import inject_into_context
    def get_context(context):
        inject_into_context(context, path="/rooms")

# Override OG image per page:
    inject_into_context(context, path="/packages/honeymoon",
                        og_image_url="https://dzionresortcoorg.com/assets/og-honeymoon.jpg")

# For individual blog posts (controller must override og_type):
    meta = get_page_meta("blog")
    meta["og_type"] = "article"
    meta["og_image"] = absolute_post_image_url
    context["page_meta"] = meta

Fix log (v2)
------------
  FIX-1  Title truncation: word-boundary + ASCII ellipsis (was UTF-8 … at char 57)
  FIX-2  Canonical trailing-slash: homepage gets trailing slash, all others don't
  FIX-3  og_type: documented that blog post controllers must override to "article"
  FIX-4  Added twitter:site + twitter:creator to every page meta bundle
  FIX-5  Added og:locale (en_IN) + og:site_name for WhatsApp/Facebook previews
  FIX-6  _kw() now logs a Frappe warning when keywords are silently dropped
  FIX-7  hreflang stub added (commented) for future Hindi/Kannada page variants
"""

from __future__ import annotations

import re
from typing import Any

# ---------------------------------------------------------------------------
# Site-level constants
# ---------------------------------------------------------------------------

SITE_URL    = "https://dzionresortcoorg.com"
SITE_NAME   = "Dzion Resort Coorg"
TWITTER_HANDLE = "@DzionResort"          # FIX-4: update to actual handle when live
OG_LOCALE   = "en_IN"                    # FIX-5: Indian English locale for FB/WhatsApp

# Default OG image (absolute URL built at runtime via get_page_meta)
DEFAULT_OG_IMAGE_PATH = "/assets/dzion_resort/images/og-default.jpg"

# Registry: page key → canonical path
PAGE_KEYS: dict[str, str] = {
    "home":               "/",
    "rooms":              "/rooms",
    "package_honeymoon":  "/packages/honeymoon",
    "package_family":     "/packages/family",
    "package_corporate":  "/packages/corporate",
    "dining":             "/dining",
    "activities":         "/activities",
    "gallery":            "/gallery",
    "about":              "/about",
    "contact":            "/contact",
    "blog":               "/blog",
}

# ---------------------------------------------------------------------------
# Private helpers
# ---------------------------------------------------------------------------

def _strip(s: str) -> str:
    """Collapse internal whitespace and strip edges."""
    return re.sub(r"\s+", " ", s.strip())


def _truncate_title(title: str, max_chars: int = 60) -> str:
    """
    FIX-1: Truncate at word boundary; use ASCII '...' not UTF-8 '…'.
    Google measures pixel width (~600 px ≈ 60 chars for mixed case),
    so 60-char hard cap is a safe proxy.
    """
    if len(title) <= max_chars:
        return title
    # Back off to the last space within the limit to avoid mid-word cuts
    cut = title[:max_chars].rsplit(" ", 1)[0]
    return cut + "..."


def _truncate_desc(desc: str, max_chars: int = 160) -> str:
    """Truncate description at word boundary; use ASCII '...'."""
    if len(desc) <= max_chars:
        return desc
    cut = desc[:max_chars].rsplit(" ", 1)[0]
    return cut + "..."


def _kw(*parts: str) -> str:
    """
    Join keyword parts into a deduplicated, comma-separated string (max 20 terms).

    FIX-6: Emits a Frappe logger warning when input keywords exceed 20 so
    developers know terms are being silently dropped; safe to ignore in prod.
    """
    seen: set[str] = set()
    out: list[str] = []
    for p in parts:
        for term in p.split(","):
            t = term.strip().lower()
            if t and t not in seen:
                seen.add(t)
                out.append(term.strip())

    if len(out) > 20:
        try:
            import frappe
            frappe.logger().warning(
                f"[meta_generator] _kw() received {len(out)} keywords; "
                f"{len(out) - 20} term(s) beyond index 20 were dropped."
            )
        except Exception:
            pass  # Outside Frappe context (tests, scripts) — fail silently

    return ", ".join(out[:20])


def _canonical(base: str, path: str) -> str:
    """
    FIX-2: Enforce consistent canonical URLs.
    - Homepage  → trailing slash:  https://dzionresortcoorg.com/
    - All others → no trailing slash: https://dzionresortcoorg.com/rooms
    This prevents Google from indexing /rooms and /rooms/ as duplicate pages.
    """
    if path == "/":
        return f"{base}/"
    return f"{base}/{path.strip('/')}"


def _page(
    title: str,
    description: str,
    keywords: str,
    og_type: str = "website",
) -> dict[str, Any]:
    """
    Build the base meta dict for a static page.

    og_type notes
    -------------
    - Static pages          → "website"  (default)
    - Blog index page       → "website"
    - Individual blog posts → "article"  (override in the blog post controller)
    - Package pages         → "website"  acceptable; "product" is non-standard for hotels

    FIX-3 reminder: blog post controllers MUST override og_type to "article":
        meta = get_page_meta("blog")
        meta["og_type"] = "article"
    """
    title       = _truncate_title(_strip(title))        # FIX-1
    description = _truncate_desc(_strip(description))   # FIX-1

    return {
        # Core HTML meta
        "title":                title,
        "description":          description,
        "keywords":             keywords,

        # Open Graph — FIX-5: og:locale + og:site_name added
        "og_title":             title,
        "og_description":       description,
        "og_type":              og_type,
        "og_locale":            OG_LOCALE,
        "og_site_name":         SITE_NAME,
        # og_url, og_image, canonical_url injected by get_page_meta() at runtime

        # Twitter / X Card — FIX-4: site + creator tags added
        "twitter_card":         "summary_large_image",
        "twitter_title":        title,
        "twitter_description":  description,
        "twitter_site":         TWITTER_HANDLE,
        "twitter_creator":      TWITTER_HANDLE,
        # twitter_image injected by get_page_meta() at runtime

        # FIX-7: hreflang stub — uncomment when Hindi/Kannada pages go live.
        # The actual list is populated in get_page_meta() once canonical is known.
        # "hreflang": [],
    }


# ---------------------------------------------------------------------------
# Per-page meta definitions
# Titles: aim 50–60 chars  |  Descriptions: aim 145–160 chars
# ---------------------------------------------------------------------------

_META_PAGES: dict[str, dict[str, Any]] = {

    "home": _page(
        title="Luxury Forest Resorts in Coorg | Dzion Resort Coorg",
        description=(
            "Stay at Dzion Resort Coorg — luxury forest immersion, private pools & misty "
            "valley views. Honeymoon, family & corporate stays. Book your Coorg escape today!"
        ),
        keywords=_kw(
            "resorts in coorg, luxury resorts in coorg, best resorts in coorg, "
            "coorg forest resort, coorg resort with private pool, honeymoon resorts in coorg, "
            "couple resorts in coorg, top 10 resorts in coorg, 3 star resorts in coorg, "
            "coorg resort packages, madikeri resort, boutique resort coorg, "
            "nature resort kodagu, resorts in kodagu, coorg boutique resort"
        ),
    ),

    "rooms": _page(
        title="Rooms & Pool Villas in Coorg | Dzion Resort Coorg",
        description=(
            "Luxury forest-facing rooms & private pool villas at Dzion Resort Coorg. "
            "Coffee plantation views, private balconies & curated comfort. Check availability now!"
        ),
        keywords=_kw(
            "coorg resort with private pool villa, luxury resorts in coorg, resorts in coorg, "
            "best resorts in coorg, coorg resort with valley view and private balcony, "
            "3 star resorts in coorg, couple resorts in coorg, madikeri resort rooms, "
            "budget luxury resort coorg, coorg forest resort, pool villa coorg, "
            "coorg resort with outdoor jacuzzi forest view, private villa coorg"
        ),
    ),

    "package_honeymoon": _page(
        title="Honeymoon Resorts in Coorg | Dzion Resort Coorg",
        description=(
            "Romantic Coorg honeymoons at Dzion — private pools, candlelight dinners & "
            "tailored couple packages. Surprise stays in the forest. Book your escape today!"
        ),
        keywords=_kw(
            "honeymoon resorts in coorg, romantic resorts in coorg for honeymoon, "
            "honeymoon package coorg with candlelight dinner, couple resorts in coorg, "
            "coorg resort for couples with jacuzzi, coorg resort for anniversary celebration, "
            "coorg resort package for 2 nights 3 days, best resorts in coorg, "
            "private pool coorg, coorg valentines day package, coorg anniversary stay"
        ),
    ),

    "package_family": _page(
        title="Family Resorts & Activities in Coorg | Dzion Resort Coorg",
        description=(
            "Family resort in Coorg with nature trails, birdwatching & activities at Dzion. "
            "Kid-friendly forest spaces & experiences. Plan your Coorg family break — book today!"
        ),
        keywords=_kw(
            "family resort in coorg with activities, resorts in coorg, best resorts in coorg, "
            "coorg resort with nature trails and birdwatching, coorg resort packages, "
            "luxury resorts in coorg, madikeri family stay, coorg summer vacation, "
            "activities coorg kids, coorg forest resort, pet friendly resort coorg, "
            "coorg resort long weekend package"
        ),
    ),

    "package_corporate": _page(
        title="Corporate Retreat Resorts in Coorg | Dzion Resort Coorg",
        description=(
            "Coorg corporate retreats at Dzion — meeting spaces, group dining & tailored "
            "team itineraries for offsites. Enquire for bulk bookings & MICE packages today!"
        ),
        keywords=_kw(
            "corporate retreat resort coorg, team outing resort near bangalore coorg, "
            "group booking resort coorg 50 people, coorg resort for office team outing, "
            "best resorts in coorg, luxury resorts in coorg, coorg resort packages, "
            "mice coorg, offsites kodagu, corporate stay madikeri, "
            "coorg resort conference hall, team building resort coorg"
        ),
    ),

    "dining": _page(
        title="Forest Dining & Local Flavors | Dzion Resort Coorg",
        description=(
            "Savor local Kodagu flavors & chef-led dining amid the forest at Dzion Resort Coorg. "
            "Romantic tables, group spreads & coffee-country ambience — reserve your table!"
        ),
        keywords=_kw(
            "coorg forest resort dining, luxury resorts in coorg, resorts in coorg, "
            "coorg coffee plantation view restaurant, best resorts in coorg, "
            "kodagu cuisine resort, romantic dinner coorg, family dining resort coorg, "
            "madikeri resort food, coorg resort packages, candlelight dinner coorg resort"
        ),
    ),

    "activities": _page(
        title="Coorg Activities & Nature Trails | Dzion Resort Coorg",
        description=(
            "Nature trails, birdwatching & misty valley viewpoints at Dzion Resort Coorg. "
            "Guided walks, plantation strolls & adventure add-ons — plan your experiences!"
        ),
        keywords=_kw(
            "coorg resort with nature trails and birdwatching, birdwatching coorg, "
            "coorg jungle resort, resorts near iruppu falls coorg, coorg resort near abbey falls, "
            "coorg resort near dubare elephant camp, best resorts in coorg, activities coorg, "
            "nature trails kodagu, forest walks coorg, coorg resort coffee plantation tour, "
            "coorg resort with trekking trails, coorg resort spa ayurveda"
        ),
    ),

    "gallery": _page(
        title="Resort Gallery — Coorg Forest Views | Dzion Resort Coorg",
        description=(
            "Explore Dzion Resort Coorg in photos — private pools, misty forests & valley vistas. "
            "See why we're among the best luxury resorts in Coorg. Book your dates!"
        ),
        keywords=_kw(
            "luxury resorts in coorg, coorg forest resort, best resorts in coorg, "
            "coorg resort with private pool, honeymoon resorts in coorg, resort photos coorg, "
            "madikeri resort gallery, boutique resort coorg, valley view resort coorg, "
            "private pool villa coorg images, dzion resort coorg photos"
        ),
    ),

    "about": _page(
        title="About Dzion — Boutique Coorg Resort | Dzion Resort Coorg",
        description=(
            "Dzion is a 3-star boutique forest resort near Madikeri. Our Kodagu story, "
            "warm hospitality & nature-first luxury define every stay. Come say hello!"
        ),
        keywords=_kw(
            "best resorts in coorg, luxury resorts in coorg, 3 star resorts in coorg, "
            "coorg forest resort, boutique resort coorg, madikeri luxury stay, "
            "dzion resort coorg, kodagu resort story, honeymoon resorts in coorg, "
            "resorts in coorg about, western ghats forest resort"
        ),
    ),

    "contact": _page(
        title="Contact & Directions — Coorg Resort | Dzion Resort Coorg",
        description=(
            "Book Dzion Resort Coorg & get directions — road trips from Bangalore, Chennai & "
            "Hyderabad, nearest airport & rail, WhatsApp & maps. We'll help plan your stay!"
        ),
        keywords=_kw(
            "resorts in coorg, coorg resort 2 hours from bangalore, luxury resorts in coorg, "
            "best resort in madikeri coorg, contact coorg resort, directions madikeri coorg, "
            "mangalore airport to coorg resort, mysore to coorg resort, dzion resort contact, "
            "coorg resort location map, book coorg resort direct"
        ),
    ),

    "blog": _page(
        title="Coorg Travel Blog & Resort Guides | Dzion Resort Coorg",
        description=(
            "Coorg travel tips, resort guides & seasonal ideas from Dzion — monsoon mist, "
            "honeymoons & itineraries. Read Kodagu stories, then book your forest escape!"
        ),
        keywords=_kw(
            "best resorts in coorg, top 10 resorts in coorg, honeymoon resorts in coorg, "
            "coorg resort in monsoon, coorg vs wayanad resort, coorg travel blog, "
            "madikeri guide, kodagu itinerary, luxury resorts in coorg tips, "
            "coorg 2 nights 3 days, resort deals coorg, coorg new year package 2026"
        ),
        # FIX-3 note: individual blog post controllers must override og_type:
        #   meta["og_type"] = "article"
        # og_type="website" is correct for the blog INDEX page only.
    ),

}


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def resolve_route_key(path: str | None) -> str | None:
    """Map a request path to a PAGE_KEYS registry key. Returns None if unknown."""
    if not path:
        return "home"
    p = path.strip().lower()
    if not p or p in ("/", "/index"):
        return "home"
    # Normalize: strip trailing slash for comparison (except root)
    p_norm = p.rstrip("/") if len(p) > 1 else p
    for key, canonical in PAGE_KEYS.items():
        c = canonical.lower().rstrip("/") or "/"
        if p_norm == c:
            return key
    return None


def get_page_meta(
    page_key: str,
    og_image_url: str | None = None,
    site_url: str | None = None,
) -> dict[str, Any]:
    """
    Return the full SEO meta bundle for a page key.

    Injects at runtime:
      canonical_url, og_url, og_image, twitter_image, hreflang

    :param page_key:     One of PAGE_KEYS (falls back to "home" if unknown).
    :param og_image_url: Absolute URL for og:image / twitter:image override.
    :param site_url:     Override site origin (default SITE_URL).
    """
    base = (site_url or SITE_URL).rstrip("/")

    if page_key not in _META_PAGES:
        page_key = "home"

    row  = dict(_META_PAGES[page_key])
    path = PAGE_KEYS.get(page_key, "/")

    # FIX-2: consistent canonical — homepage gets slash, all others don't
    canonical = _canonical(base, path)

    img = og_image_url or f"{base}{DEFAULT_OG_IMAGE_PATH}"

    row["canonical_url"]  = canonical
    row["og_url"]         = canonical
    row["og_image"]       = img
    row["twitter_image"]  = img

    # FIX-7: hreflang — English entry always present; Hindi stub ready to activate
    row["hreflang"] = [
        {"lang": "en", "url": canonical},
        # Uncomment below when Hindi pages go live:
        # {"lang": "hi", "url": f"{base}/hi{path}"},
        # Uncomment below when Kannada pages go live:
        # {"lang": "kn", "url": f"{base}/kn{path}"},
        {"lang": "x-default", "url": canonical},
    ]

    return row


def get_meta_for_route(
    path: str | None,
    og_image_url: str | None = None,
    site_url: str | None = None,
) -> dict[str, Any]:
    """
    Resolve a raw request path (e.g. frappe.request.path) to a meta bundle.
    Falls back to homepage meta for unregistered routes.
    """
    key = resolve_route_key(path) or "home"
    return get_page_meta(key, og_image_url=og_image_url, site_url=site_url)


def inject_into_context(
    context: dict[str, Any],
    path: str | None = None,
    **kwargs: Any,
) -> None:
    """
    Merge the full SEO meta bundle into a Frappe get_context() dict.

    Sets:
      context["page_meta"]   → full meta bundle (used by base.html template)
      context["title"]       → page title (Frappe built-in, if not already set)
      context["description"] → meta description (if not already set)

    Example usage in www/rooms.py:
        from dzion_resort.seo.meta_generator import inject_into_context

        def get_context(context):
            inject_into_context(context, path="/rooms")

    Blog post controller example (override og_type after inject):
        def get_context(context):
            inject_into_context(context, path="/blog",
                                og_image_url=get_url(doc.cover_image))
            context["page_meta"]["og_type"]  = "article"
            context["page_meta"]["og_title"] = doc.title
            context["page_meta"]["title"]    = doc.title
    """
    meta = get_meta_for_route(path, **kwargs)
    context["page_meta"] = meta
    context.setdefault("title", meta.get("title"))
    context.setdefault("description", meta.get("description"))


# ---------------------------------------------------------------------------
# CLI audit (python -m dzion_resort.seo.meta_generator)
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import json

    print("\n=== Dzion Resort Coorg — meta_generator audit ===\n")
    for key in PAGE_KEYS:
        m = get_page_meta(key)
        t_len = len(m["title"])
        d_len = len(m["description"])
        t_flag = "✅" if t_len <= 60  else f"⚠️  {t_len} chars"
        d_flag = "✅" if d_len <= 160 else f"⚠️  {d_len} chars"

        print(f"[{key}]")
        print(f"  title       ({t_len:>3} chars) {t_flag}  →  {m['title']}")
        print(f"  description ({d_len:>3} chars) {d_flag}  →  {m['description'][:80]}...")
        print(f"  canonical   →  {m['canonical_url']}")
        print(f"  og:type     →  {m['og_type']}")
        print(f"  hreflang    →  {json.dumps(m['hreflang'])}")
        print()