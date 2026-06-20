# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Distinct-value helpers for desk autocomplete (parity with desktop DatabaseManager)."""

from __future__ import annotations

import re
from typing import Any

import frappe

from txt_analysis.api.auth import require_desk_user

_TOKEN_SPLIT = re.compile(r"[,;\n]+")


def _distinct_pluck(doctype: str, fieldname: str) -> list[str]:
	"""Unique non-empty string values; respects row-level permissions via get_all."""
	rows = frappe.get_all(doctype, pluck=fieldname, limit_page_length=0)
	out: set[str] = set()
	for row in rows:
		if row is None:
			continue
		s = str(row).strip()
		if s:
			out.add(s)
	return sorted(out)


def _tokens_from_field(doctype: str, fieldname: str) -> list[str]:
	"""Split list-style text fields on comma, semicolon, or newline (desktop behavior)."""
	rows = frappe.get_all(
		doctype,
		filters={fieldname: ["is", "set"]},
		pluck=fieldname,
		limit_page_length=0,
	)
	tokens: set[str] = set()
	for val in rows:
		if not val:
			continue
		for part in _TOKEN_SPLIT.split(str(val)):
			t = part.strip()
			if t:
				tokens.add(t)
	return sorted(tokens)


@frappe.whitelist()
def get_suggestions() -> dict[str, Any]:
	"""Return suggestion lists for Research Source and Content Analysis forms."""
	require_desk_user()
	return {
		"research_source": {
			"source_type": _distinct_pluck("Research Source", "source_type"),
			"country": _distinct_pluck("Research Source", "country"),
			"city": _distinct_pluck("Research Source", "city"),
			"ownership": _distinct_pluck("Research Source", "ownership"),
		},
		"research_content": {
			"title": _distinct_pluck("Research Content", "title"),
		},
		"content_analysis": {
			"classification": _distinct_pluck("Content Analysis", "classification"),
			"list_coordinates": _distinct_pluck("Content Analysis", "list_coordinates"),
			"list_names_people": _tokens_from_field("Content Analysis", "list_names_people"),
			"list_names_places": _tokens_from_field("Content Analysis", "list_names_places"),
			"list_sides": _tokens_from_field("Content Analysis", "list_sides"),
		},
	}
