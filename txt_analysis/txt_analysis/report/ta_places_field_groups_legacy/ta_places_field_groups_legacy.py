# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_places_mentioned`` (GROUP BY raw field value)."""

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import TAB_CA, report_filters


def execute(filters: dict | None = None):
	f = report_filters(filters)
	limit_n = max(1, min(cint(f.get("limit") or 30), 500))
	columns = [
		{"label": _("Places field"), "fieldname": "list_names_places", "fieldtype": "Text", "width": 280},
		{"label": _("Row count"), "fieldname": "mention_count", "fieldtype": "Int", "width": 110},
	]
	query = f"""
		SELECT list_names_places, COUNT(*) AS cnt
		FROM {TAB_CA}
		WHERE list_names_places IS NOT NULL AND TRIM(list_names_places) != ''
		GROUP BY list_names_places
		ORDER BY cnt DESC
		LIMIT {limit_n:d}
	"""
	return columns, frappe.db.sql(query, as_list=True)
