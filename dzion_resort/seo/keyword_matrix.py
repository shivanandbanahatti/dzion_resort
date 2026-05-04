"""
Comprehensive SEO keyword matrix for Dzion Resort Coorg.
dzionresortcoorg.com | Coorg (Kodagu), Karnataka, India

UPGRADE LOG (v2):
  - Added voice/near-me, vernacular, OTA-bypass, experience, trust/review buckets
  - Added LSI terms for topical authority signals
  - Added negative keywords to exclude from ad spend / internal linking
  - Added 2026 seasonal hooks
  - Added PILLAR_MAP: keyword → target URL slug (content team ready)
  - Added KEYWORD_META: volume tier + intent type per keyword

Intent types:
  informational  → blog posts, guides, FAQs
  navigational   → brand/direct pages
  commercial     → comparison, review, ranking pages
  transactional  → package, booking, rooms pages
"""

from __future__ import annotations

# ─── Site context ────────────────────────────────────────────────────────────

SITE_NAME   = "Dzion Resort Coorg"
SITE_DOMAIN = "dzionresortcoorg.com"
REGION      = "Coorg (Kodagu), Karnataka, India"

# ─── Core keyword matrix ─────────────────────────────────────────────────────

KEYWORD_MATRIX: dict[str, list[str]] = {

    # ── Tier 1: High volume, high intent ──────────────────────────────────────
    # Target: Homepage, hub landing pages, category pages
    "primary": [
        "resorts in coorg",
        "luxury resorts in coorg",
        "best resorts in coorg",
        "coorg forest resort",
        "coorg resort with private pool",
        "honeymoon resorts in coorg",
        "couple resorts in coorg",
        "top 10 resorts in coorg",
        "3 star resorts in coorg",
        "coorg resort packages",
        "coorg boutique resort",
        "coorg nature resort",
        "premium resorts in coorg",
        "coorg resort booking",
        "resorts in kodagu",                 # official district name — large ignored segment
    ],

    # ── Tier 2: Long-tail, high conversion ────────────────────────────────────
    # Target: Package pages, room pages, experience landing pages, blog clusters
    "long_tail": [
        "coorg resort with private pool villa",
        "honeymoon package coorg with candlelight dinner",
        "coorg resort near abbey falls",
        "coorg jungle resort with treehouse",
        "coorg resort for couples with jacuzzi",
        "romantic resorts in coorg for honeymoon",
        "coorg resort package for 2 nights 3 days",
        "family resort in coorg with activities",
        "pet friendly resort coorg",
        "coorg resort with nature trails and birdwatching",
        "coorg resort near dubare elephant camp",
        "resorts in coorg near raja seat",
        "coorg resort with coffee plantation view",
        "coorg resort with valley view and private balcony",
        "best resort in madikeri coorg",
        "budget luxury resort coorg",
        "coorg resort all inclusive package",
        "coorg resort for anniversary celebration",
        "coorg resort with bonfire at night",
        "coorg resort with waterfall view",
        "coorg resort with yoga and wellness",
        "coorg resort with outdoor jacuzzi forest view",
        "coorg resort with trekking trails",
        "coorg luxury tent resort",
        "coorg resort with spice garden tour",
        "private villa in coorg with pool",
        "coorg resort with stargazing deck",
        "coorg resort 3 nights couples",
        "coorg resort breakfast included couple",
        "coorg resort room with fireplace",
    ],

    # ── Tier 3: Geo-intent ────────────────────────────────────────────────────
    # Target: Location landing pages, FAQs, "how to reach" blog posts, Google Maps SEO
    "location_based": [
        "resorts in madikeri",
        "resorts in virajpet coorg",
        "resorts near kushalnagar coorg",
        "coorg resort 2 hours from bangalore",
        "resorts near iruppu falls coorg",
        "resorts in gonikoppal coorg",
        "resort near mysore coorg",
        "coorg resort near mangalore",
        "resort coorg 4 hours from chennai",
        "coorg resort near chelavara falls",
        "resorts near nagarhole national park coorg",
        "coorg resort near brahmagiri wildlife sanctuary",
    ],

    # ── Tier 4: Voice search & near-me ───────────────────────────────────────
    # Target: Schema FAQ, Google Business Profile Q&A, mobile-first pages
    # These are conversational — full question form is intentional
    "voice_and_near_me": [
        "resorts near me in coorg",
        "best resort to stay tonight in coorg",
        "which resort is best for honeymoon in coorg",
        "is coorg good for couples",
        "how far is coorg from bangalore",
        "which month is best to visit coorg resort",
        "resort in coorg with pool near me",
        "can we visit coorg in monsoon",
        "coorg resort for 2 days weekend trip",
        "best coorg resort for family with kids",
        "which is the most romantic resort in coorg",
    ],

    # ── Tier 5: Vernacular / Hinglish ─────────────────────────────────────────
    # Target: Hindi blog posts, Hinglish meta tags, regional content
    # High-volume from Hindi-belt travellers (Delhi, Mumbai, Pune, Hyderabad)
    "vernacular_hinglish": [
        "coorg mein resort",
        "coorg jungle resort booking",
        "coorg honeymoon ke liye resort",
        "coorg resort 2 din ka package",
        "coorg resort waterfall view",
        "kodagu resort booking",
        "coorg mei ghumne ki jagah",
        "coorg trip planning resort",
    ],

    # ── Tier 6: Seasonal & calendar hooks ────────────────────────────────────
    # Target: Seasonal landing pages, blog posts, Google Posts, email campaigns
    "seasonal_intent": [
        "coorg resort in monsoon",
        "coorg resort december trip",
        "coorg new year package 2026",
        "coorg resort summer vacation",
        "coorg resort long weekend package",
        "coorg resort christmas package 2025",
        "coorg ooty combined trip resort",
        "coorg resort diwali getaway",
        "coorg resort eid special package",
        "coorg resort pongal trip",
        "coorg resort independence day weekend",
        "coorg resort october trip",
        "coorg resort after rain season",
        "coorg resort valentines day package",
    ],

    # ── Tier 7: Comparison & ranking ─────────────────────────────────────────
    # Target: Comparison blog posts, review pages, FAQ schema, SERP feature capture
    "comparison_ranking": [
        "top 10 resorts in coorg with price",
        "best coorg resorts tripadvisor",
        "coorg vs wayanad resort which is better",
        "coorg resort 5000 per night",
        "coorg resort under 10000 for couple",
        "best coorg resort with breakfast included",
        "coorg resort with best reviews",
        "top rated coorg resort 2024",
        "coorg resort vs homestay which is better",
        "5 star vs 3 star resort coorg",
        "coorg resort vs ooty resort for couples",
        "makemytrip vs direct booking coorg resort",
    ],

    # ── Tier 8: Trust & review keywords ──────────────────────────────────────
    # Target: Review landing page, testimonials page, Google Business FAQ
    # High conversion — user already sold on Coorg, validating your specific property
    "trust_review": [
        "dzion resort coorg reviews",
        "dzion resort coorg honest review",
        "dzion resort coorg rating",
        "is dzion resort coorg worth it",
        "dzion resort coorg tripadvisor",
        "dzion resort coorg photos",
        "dzion resort coorg booking experience",
        "coorg resort guest reviews",
        "coorg forest resort verified reviews",
    ],

    # ── Tier 9: Brand / direct booking (OTA-bypass) ───────────────────────────
    # Target: Homepage, contact page, booking widget — WIN your brand SERP
    "brand_direct": [
        "dzion resort coorg",
        "dzion resort coorg official website",
        "dzion resort coorg direct booking",
        "dzion resort coorg contact number",
        "dzion resort coorg price",
        "dzion resort coorg address",
        "dzionresortcoorg.com",
        "book dzion resort coorg",
    ],

    # ── Tier 10: Experience & activity keywords ───────────────────────────────
    # Target: Activities page, experience landing pages, blog posts
    "experience_activity": [
        "coorg resort with river rafting",
        "coorg resort with zip lining",
        "coorg resort bird watching packages",
        "coorg resort coffee plantation tour",
        "coorg resort with cooking class",
        "coorg resort with elephant interaction dubare",
        "coorg resort with trekking to brahmagiri",
        "coorg resort with waterfall trekking",
        "coorg resort with cycling trails",
        "coorg resort with spa and ayurveda",
        "coorg resort with campfire and music",
        "coorg resort with sunrise point",
        "coorg resort with fishing experience",
    ],

    # ── Tier 11: Corporate & group ────────────────────────────────────────────
    # Target: Corporate retreat page, group booking page, inquiry form
    "corporate_group": [
        "corporate retreat resort coorg",
        "team outing resort near bangalore coorg",
        "group booking resort coorg 50 people",
        "coorg resort for office team outing",
        "coorg resort conference hall",
        "MICE resort coorg",
        "coorg resort corporate package with activities",
        "resort for team building near bangalore",
        "coorg resort group discount",
        "offsite venue coorg 100 people",
    ],

    # ── Tier 12: LSI / Topical authority terms ────────────────────────────────
    # These are NOT target keywords — inject naturally into page body copy
    # Google uses these to confirm you are a genuine topical authority on Coorg stays
    "lsi_topical_authority": [
        "Kodagu district stay",
        "Western Ghats forest resort",
        "coffee estate bungalow Karnataka",
        "Cauvery river valley accommodation",
        "Coorg wildlife corridor stay",
        "misty hills Karnataka resort",
        "endemic birds Coorg stay",
        "Kodava culture experience",
        "homestay vs resort Coorg",
        "jungle lodge Karnataka",
        "coffee aroma morning Coorg",
        "monsoon mist valley view",
        "eco resort Karnataka forest",
    ],

}

# ─── Negative keywords (do NOT target / exclude from Google Ads) ─────────────
# Prevents wasted crawl budget and irrelevant ad spend

NEGATIVE_KEYWORDS: list[str] = [
    "free",
    "cheap coorg resort",
    "coorg resort jobs",
    "coorg resort franchise",
    "coorg resort careers",
    "coorg oyo rooms",
    "coorg dormitory",
    "coorg hostel",
    "coorg tent camping free",
    "coorg resort images download",
    "coorg resort wikipedia",
]

# ─── Pillar map: keyword → target URL slug ───────────────────────────────────
# Used by content team to ensure no keyword cannibalisation across pages.
# Format: "keyword": "/slug"

PILLAR_MAP: dict[str, str] = {
    # Homepage
    "resorts in coorg":                              "/",
    "luxury resorts in coorg":                       "/",
    "best resorts in coorg":                         "/",
    "coorg forest resort":                           "/",
    "coorg boutique resort":                         "/",
    "dzion resort coorg":                            "/",
    "dzion resort coorg official website":           "/",

    # Rooms / Villas
    "coorg resort with private pool":                "/rooms",
    "private villa in coorg with pool":              "/rooms",
    "coorg resort room with fireplace":              "/rooms",
    "coorg resort with outdoor jacuzzi forest view": "/rooms",
    "coorg luxury tent resort":                      "/rooms",

    # Honeymoon package
    "honeymoon resorts in coorg":                    "/packages/honeymoon",
    "couple resorts in coorg":                       "/packages/honeymoon",
    "honeymoon package coorg with candlelight dinner": "/packages/honeymoon",
    "coorg resort for couples with jacuzzi":         "/packages/honeymoon",
    "romantic resorts in coorg for honeymoon":       "/packages/honeymoon",
    "coorg resort for anniversary celebration":      "/packages/honeymoon",
    "coorg resort valentines day package":           "/packages/honeymoon",

    # Family package
    "family resort in coorg with activities":        "/packages/family",
    "best coorg resort for family with kids":        "/packages/family",
    "pet friendly resort coorg":                     "/packages/family",

    # Corporate / group
    "corporate retreat resort coorg":                "/packages/corporate",
    "team outing resort near bangalore coorg":       "/packages/corporate",
    "MICE resort coorg":                             "/packages/corporate",
    "group booking resort coorg 50 people":          "/packages/corporate",
    "offsite venue coorg 100 people":                "/packages/corporate",

    # Activities
    "coorg resort with trekking trails":             "/activities",
    "coorg resort bird watching packages":           "/activities",
    "coorg resort coffee plantation tour":           "/activities",
    "coorg resort with river rafting":               "/activities",
    "coorg resort with spa and ayurveda":            "/activities",
    "coorg resort with campfire and music":          "/activities",

    # Blog posts (SEO articles)
    "top 10 resorts in coorg with price":            "/blog/top-10-resorts-in-coorg",
    "coorg vs wayanad resort which is better":       "/blog/coorg-vs-wayanad-resort",
    "coorg resort in monsoon":                       "/blog/coorg-resort-monsoon-guide",
    "coorg 2 nights 3 days package":                 "/blog/coorg-2n3d-itinerary",
    "coorg resort with bonfire at night":            "/blog/coorg-night-experiences",
    "how far is coorg from bangalore":               "/blog/how-to-reach-coorg",
    "coorg new year package 2026":                   "/blog/coorg-new-year-2026",

    # Contact / location
    "dzion resort coorg address":                    "/contact",
    "dzion resort coorg contact number":             "/contact",
    "coorg resort 2 hours from bangalore":           "/contact",

    # Reviews
    "dzion resort coorg reviews":                    "/reviews",
    "dzion resort coorg tripadvisor":                "/reviews",
    "is dzion resort coorg worth it":                "/reviews",
}

# ─── Keyword metadata: volume tier + intent type ─────────────────────────────
# volume: "high" | "medium" | "low"
# intent: "informational" | "navigational" | "commercial" | "transactional"
# Prioritise: transactional HIGH first → commercial HIGH → informational MEDIUM

KEYWORD_META: dict[str, dict[str, str]] = {
    "resorts in coorg":                         {"volume": "high",   "intent": "transactional"},
    "luxury resorts in coorg":                  {"volume": "high",   "intent": "commercial"},
    "best resorts in coorg":                    {"volume": "high",   "intent": "commercial"},
    "top 10 resorts in coorg":                  {"volume": "high",   "intent": "commercial"},
    "honeymoon resorts in coorg":               {"volume": "high",   "intent": "transactional"},
    "couple resorts in coorg":                  {"volume": "high",   "intent": "transactional"},
    "coorg resort packages":                    {"volume": "high",   "intent": "transactional"},
    "coorg resort with private pool":           {"volume": "medium", "intent": "transactional"},
    "coorg forest resort":                      {"volume": "medium", "intent": "transactional"},
    "3 star resorts in coorg":                  {"volume": "medium", "intent": "commercial"},
    "family resort in coorg with activities":   {"volume": "medium", "intent": "transactional"},
    "corporate retreat resort coorg":           {"volume": "medium", "intent": "transactional"},
    "coorg resort in monsoon":                  {"volume": "medium", "intent": "informational"},
    "coorg vs wayanad resort which is better":  {"volume": "medium", "intent": "commercial"},
    "coorg resort near abbey falls":            {"volume": "low",    "intent": "transactional"},
    "coorg resort with coffee plantation view": {"volume": "low",    "intent": "transactional"},
    "coorg resort with bonfire at night":       {"volume": "low",    "intent": "transactional"},
    "coorg resort with stargazing deck":        {"volume": "low",    "intent": "transactional"},
    "dzion resort coorg":                       {"volume": "low",    "intent": "navigational"},
    "dzion resort coorg reviews":               {"volume": "low",    "intent": "commercial"},
    "dzion resort coorg direct booking":        {"volume": "low",    "intent": "navigational"},
}

# ─── Utility functions ────────────────────────────────────────────────────────

def all_keywords_flat() -> list[str]:
    """Return deduplicated flat list of all target keywords (excludes LSI & negatives)."""
    excluded_buckets = {"lsi_topical_authority"}
    seen: set[str] = set()
    out: list[str] = []
    for bucket_name, bucket in KEYWORD_MATRIX.items():
        if bucket_name in excluded_buckets:
            continue
        for kw in bucket:
            k = kw.strip().lower()
            if k not in seen:
                seen.add(k)
                out.append(kw)
    return out


def keywords_by_intent(intent: str) -> list[str]:
    """Return all keywords matching a given intent type from KEYWORD_META."""
    return [kw for kw, meta in KEYWORD_META.items() if meta["intent"] == intent]


def keywords_by_volume(volume: str) -> list[str]:
    """Return all keywords matching a given volume tier from KEYWORD_META."""
    return [kw for kw, meta in KEYWORD_META.items() if meta["volume"] == volume]


def page_keywords(slug: str) -> list[str]:
    """Return all keywords mapped to a given URL slug via PILLAR_MAP."""
    return [kw for kw, s in PILLAR_MAP.items() if s == slug]


def audit_summary() -> dict[str, int]:
    """Quick count audit across all buckets."""
    return {
        bucket: len(keywords)
        for bucket, keywords in KEYWORD_MATRIX.items()
    } | {
        "TOTAL_TARGET_KEYWORDS": len(all_keywords_flat()),
        "NEGATIVE_KEYWORDS": len(NEGATIVE_KEYWORDS),
        "PILLAR_MAPPED": len(PILLAR_MAP),
        "METADATA_TAGGED": len(KEYWORD_META),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_summary(), indent=2))