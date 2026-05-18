# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_content_with_analysis`` (inner join on analysis)."""

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import TAB_CA, TAB_RC, TAB_RS


def execute(filters: dict | None = None):
	columns = [
		{
			"label": _("Content"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Content",
			"width": 140,
		},
		{"label": _("Source name"), "fieldname": "source_name", "fieldtype": "Data", "width": 160},
		{"label": _("Classification"), "fieldname": "classification", "fieldtype": "Data", "width": 140},
		{"label": _("People"), "fieldname": "list_names_people", "fieldtype": "Text", "width": 200},
		{"label": _("Places"), "fieldname": "list_names_places", "fieldtype": "Text", "width": 200},
		{"label": _("Created"), "fieldname": "creation", "fieldtype": "Datetime", "width": 160},
	]
	query = f"""
		SELECT c.name, s.source_name, a.classification, a.list_names_people, a.list_names_places, c.creation
		FROM {TAB_RC} c
		INNER JOIN {TAB_CA} a ON a.content = c.name
		LEFT JOIN {TAB_RS} s ON s.name = c.source
		ORDER BY c.creation DESC
	"""
	return columns, frappe.db.sql(query, as_list=True)
