# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Lightweight, cached table-scale metrics (warmed by the daily scheduler)."""

from __future__ import annotations

from typing import Any

import frappe

from txt_analysis.api.auth import require_desk_user
from txt_analysis.utils.site_scale import get_cached_site_scale_snapshot


@frappe.whitelist()
def get_site_scale_snapshot() -> dict[str, Any]:
	"""Return row counts and orphan-analysis signal for the current site.

	Data is cached for roughly one day and refreshed by ``txt_analysis.tasks.daily``.
	If the cache is cold, this call computes once and stores it.
	"""
	require_desk_user()
	return get_cached_site_scale_snapshot()
