# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_content_by_country``."""

import frappe
from frappe import _
from frappe.utils import flt

from txt_analysis.txt_analysis.report.report_common import TAB_RC, TAB_RS, report_chart


def execute(filters: dict | None = None):
	columns = [
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 140},
		{"label": _("Content count"), "fieldname": "content_count", "fieldtype": "Int", "width": 120},
		{
			"label": _("Avg content importance"),
			"fieldname": "avg_importance",
			"fieldtype": "Float",
			"width": 160,
		},
	]
	query = f"""
		SELECT s.country, COUNT(c.name), AVG(c.importance)
		FROM {TAB_RS} s
		LEFT JOIN {TAB_RC} c ON c.source = s.name
		WHERE s.country IS NOT NULL AND s.country != ''
		GROUP BY s.country
		ORDER BY COUNT(c.name) DESC
	"""
	rows = frappe.db.sql(query, as_list=True)
	chart = None
	if rows:
		lim = rows[:14]
		chart = report_chart(
			[str(r[0]) for r in lim],
			[flt(r[2]) for r in lim],
			"bar",
			dataset_name=_("Avg imp."),
			fieldtype="Float",
		)
	return columns, rows, None, chart
