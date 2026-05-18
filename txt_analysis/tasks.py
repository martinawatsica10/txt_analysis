# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Bench scheduler hooks (``hooks.scheduler_events``)."""

from __future__ import annotations

import frappe

from txt_analysis.utils.site_scale import refresh_site_scale_cache


def daily() -> None:
	"""Light integrity checks for operators; safe to run on every site."""
	orphan = frappe.db.sql(
		"""
		SELECT COUNT(*)
		FROM `tabContent Analysis` ca
		LEFT JOIN `tabResearch Content` c ON c.name = ca.content
		WHERE c.name IS NULL
		"""
	)[0][0]
	if orphan:
		frappe.logger("txt_analysis").warning(
			"Content Analysis rows with missing Research Content link: %s",
			orphan,
		)

	refresh_site_scale_cache()
