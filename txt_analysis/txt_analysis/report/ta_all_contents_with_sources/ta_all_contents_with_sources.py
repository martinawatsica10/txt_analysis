# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_all_contents`` template."""

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import TAB_RC, TAB_RS


def execute(filters: dict | None = None):
	columns = [
		{
			"label": _("Content"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Content",
			"width": 140,
		},
		{"label": _("Title"), "fieldname": "title", "fieldtype": "Data", "width": 200},
		{
			"label": _("Source"),
			"fieldname": "source",
			"fieldtype": "Link",
			"options": "Research Source",
			"width": 130,
		},
		{"label": _("Source name"), "fieldname": "source_name", "fieldtype": "Data", "width": 160},
		{"label": _("Importance"), "fieldname": "importance", "fieldtype": "Float", "width": 100},
		{"label": _("Pipeline status"), "fieldname": "content_status", "fieldtype": "Data", "width": 130},
		{"label": _("Created"), "fieldname": "creation", "fieldtype": "Datetime", "width": 160},
	]
	query = f"""
		SELECT c.name, c.title, c.source, s.source_name, c.importance, c.content_status, c.creation
		FROM {TAB_RC} c
		LEFT JOIN {TAB_RS} s ON s.name = c.source
		ORDER BY c.creation DESC
	"""
	return columns, frappe.db.sql(query, as_list=True)
