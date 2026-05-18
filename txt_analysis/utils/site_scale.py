# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Site-wide row counts and light integrity signals (cached for desk / ops)."""

from __future__ import annotations

from typing import Any

import frappe

_CACHE_KEY = "ta:site_scale:v1"
_CACHE_TTL_SEC = 90 * 60  # refreshed daily; long TTL avoids stampede between scheduler runs


def compute_site_scale_snapshot() -> dict[str, Any]:
	"""Compute fresh counts (permission-free SQL on metadata tables)."""
	orphan = frappe.db.sql(
		"""
		SELECT COUNT(*)
		FROM `tabContent Analysis` ca
		LEFT JOIN `tabResearch Content` c ON c.name = ca.content
		WHERE c.name IS NULL
		"""
	)[0][0]
	relations = frappe.db.sql(
		"SELECT COUNT(*) FROM `tabResearch Content Relation`",
	)[0][0]
	return {
		"research_sources": frappe.db.count("Research Source"),
		"research_contents": frappe.db.count("Research Content"),
		"content_analysis_rows": frappe.db.count("Content Analysis"),
		"content_relations": int(relations),
		"orphan_analysis_rows": int(orphan),
	}


def refresh_site_scale_cache() -> dict[str, Any]:
	"""Persist snapshot to Redis / local cache (called from scheduler)."""
	data = compute_site_scale_snapshot()
	frappe.cache.set_value(_CACHE_KEY, data, expires_in_sec=_CACHE_TTL_SEC)
	return data


def get_cached_site_scale_snapshot() -> dict[str, Any]:
	"""Return scheduler-warmed counts, or compute once if cache is cold."""
	val = frappe.cache.get_value(_CACHE_KEY)
	if isinstance(val, dict):
		return val
	return refresh_site_scale_cache()
