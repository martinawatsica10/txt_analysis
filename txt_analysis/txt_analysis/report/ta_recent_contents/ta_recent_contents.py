# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_recent_content`` (SQLite datetime → MariaDB INTERVAL)."""

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import TAB_RC, TAB_RS, report_filters


def execute(filters: dict | None = None):
	f = report_filters(filters)
	days = max(1, min(cint(f.get("days") or 30), 365))
	columns = [
		{
			"label": _("Content"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Content",
			"width": 140,
		},
		{"label": _("Title"), "fieldname": "title", "fieldtype": "Data", "width": 200},
		{"label": _("Source name"), "fieldname": "source_name", "fieldtype": "Data", "width": 160},
		{"label": _("Source type"), "fieldname": "source_type", "fieldtype": "Data", "width": 120},
		{"label": _("Created"), "fieldname": "creation", "fieldtype": "Datetime", "width": 160},
	]
	query = f"""
		SELECT c.name, c.title, s.source_name, s.source_type, c.creation
		FROM {TAB_RC} c
		LEFT JOIN {TAB_RS} s ON s.name = c.source
		WHERE c.creation >= DATE_SUB(NOW(), INTERVAL {days:d} DAY)
		ORDER BY c.creation DESC
	"""
	return columns, frappe.db.sql(query, as_list=True)
