# SEO utilities for Dzion Resort Coorg (Frappe website)

from dzion_resort.seo.keyword_matrix import KEYWORD_MATRIX
from dzion_resort.seo.meta_generator import (
	DEFAULT_OG_IMAGE_PATH,
	SITE_URL,
	get_meta_for_route,
	get_page_meta,
	resolve_route_key,
)
from dzion_resort.seo.schema import get_json_ld_for_page

__all__ = [
	"DEFAULT_OG_IMAGE_PATH",
	"KEYWORD_MATRIX",
	"SITE_URL",
	"get_json_ld_for_page",
	"get_meta_for_route",
	"get_page_meta",
	"resolve_route_key",
]
