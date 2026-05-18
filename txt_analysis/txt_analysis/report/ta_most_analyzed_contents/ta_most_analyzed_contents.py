# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_most_analyzed_content``."""

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import TAB_CA, TAB_RC, TAB_RS, report_filters


def execute(filters: dict | None = None):
	f = report_filters(filters)
	limit_n = max(1, min(cint(f.get("limit") or 20), 200))
	columns = [
		{
			"label": _("Content"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Content",
			"width": 140,
		},
		{"label": _("Preview"), "fieldname": "preview", "fieldtype": "Text", "width": 220},
		{"label": _("Source name"), "fieldname": "source_name", "fieldtype": "Data", "width": 160},
		{"label": _("Analysis rows"), "fieldname": "analysis_count", "fieldtype": "Int", "width": 120},
	]
	query = f"""
		SELECT
			c.name,
			LEFT(c.content_data, 160),
			MAX(s.source_name),
			COUNT(a.name)
		FROM {TAB_RC} c
		LEFT JOIN {TAB_RS} s ON s.name = c.source
		LEFT JOIN {TAB_CA} a ON a.content = c.name
		GROUP BY c.name, c.content_data
		HAVING COUNT(a.name) > 0
		ORDER BY COUNT(a.name) DESC
		LIMIT {limit_n:d}
	"""
	return columns, frappe.db.sql(query, as_list=True)
