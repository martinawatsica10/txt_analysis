# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_most_active_sources``."""

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import TAB_RC, TAB_RS, report_filters


def execute(filters: dict | None = None):
	f = report_filters(filters)
	limit_n = max(1, min(cint(f.get("limit") or 20), 200))
	columns = [
		{
			"label": _("Source"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Source",
			"width": 140,
		},
		{"label": _("Type"), "fieldname": "source_type", "fieldtype": "Data", "width": 120},
		{"label": _("Content count"), "fieldname": "content_count", "fieldtype": "Int", "width": 120},
		{"label": _("Last content"), "fieldname": "last_content", "fieldtype": "Datetime", "width": 160},
	]
	query = f"""
		SELECT s.name, s.source_type, COUNT(c.name), MAX(c.creation)
		FROM {TAB_RS} s
		LEFT JOIN {TAB_RC} c ON c.source = s.name
		GROUP BY s.name, s.source_type
		HAVING COUNT(c.name) > 0
		ORDER BY COUNT(c.name) DESC
		LIMIT {limit_n:d}
	"""
	return columns, frappe.db.sql(query, as_list=True)
