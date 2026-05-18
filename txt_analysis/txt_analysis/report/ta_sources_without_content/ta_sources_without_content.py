# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_sources_without_content``."""

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import TAB_RC, TAB_RS


def execute(filters: dict | None = None):
	columns = [
		{
			"label": _("Source"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Source",
			"width": 140,
		},
		{"label": _("Source name"), "fieldname": "source_name", "fieldtype": "Data", "width": 180},
		{"label": _("Type"), "fieldname": "source_type", "fieldtype": "Data", "width": 120},
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 100},
		{"label": _("Created"), "fieldname": "creation", "fieldtype": "Datetime", "width": 160},
	]
	query = f"""
		SELECT s.name, s.source_name, s.source_type, s.country, s.creation
		FROM {TAB_RS} s
		LEFT JOIN {TAB_RC} c ON c.source = s.name
		WHERE c.name IS NULL
		ORDER BY s.creation DESC
	"""
	return columns, frappe.db.sql(query, as_list=True)
