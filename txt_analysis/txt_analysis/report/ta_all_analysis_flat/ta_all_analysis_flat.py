# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_all_analysis`` template (tabular; content body truncated)."""

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import TAB_CA, TAB_RC, TAB_RS


def execute(filters: dict | None = None):
	columns = [
		{
			"label": _("Analysis"),
			"fieldname": "analysis",
			"fieldtype": "Link",
			"options": "Content Analysis",
			"width": 130,
		},
		{
			"label": _("Content"),
			"fieldname": "content",
			"fieldtype": "Link",
			"options": "Research Content",
			"width": 130,
		},
		{"label": _("Classification"), "fieldname": "classification", "fieldtype": "Data", "width": 140},
		{"label": _("Source name"), "fieldname": "source_name", "fieldtype": "Data", "width": 160},
		{"label": _("Content preview"), "fieldname": "content_preview", "fieldtype": "Text", "width": 280},
		{"label": _("Analysis date"), "fieldname": "date_analysis", "fieldtype": "Datetime", "width": 160},
	]
	query = f"""
		SELECT
			a.name,
			a.content,
			a.classification,
			s.source_name,
			LEFT(c.content_data, 400),
			a.date_analysis
		FROM {TAB_CA} a
		LEFT JOIN {TAB_RC} c ON c.name = a.content
		LEFT JOIN {TAB_RS} s ON s.name = c.source
		ORDER BY a.modified DESC
	"""
	return columns, frappe.db.sql(query, as_list=True)
