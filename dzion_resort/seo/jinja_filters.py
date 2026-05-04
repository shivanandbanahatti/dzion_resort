"""Jinja filters for website templates."""

from __future__ import annotations

from dzion_resort.seo.webp_utils import webp_url_for_path


def dzion_webp_url(path: str | None) -> str:
	"""Return WebP URL when browser supports it and a sibling .webp exists."""
	return webp_url_for_path(path)


def lazy_img(html: str | None) -> str:
	"""Add loading=\"lazy\" and decoding=\"async\" to <img> tags (below-the-fold content)."""
	if not html:
		return ""
	s = html
	# Skip if already has loading=
	if 'loading=' in s:
		return s
	return s.replace("<img ", '<img loading="lazy" decoding="async" ')
