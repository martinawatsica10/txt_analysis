# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_content_importance_stats``."""

import frappe
from frappe import _
from frappe.utils import flt

from txt_analysis.txt_analysis.report.report_common import TAB_RC, TAB_RS, report_chart


def execute(filters: dict | None = None):
	columns = [
		{
			"label": _("Source"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Source",
			"width": 130,
		},
		{"label": _("Source name"), "fieldname": "source_name", "fieldtype": "Data", "width": 160},
		{
			"label": _("Avg content importance"),
			"fieldname": "avg_c_importance",
			"fieldtype": "Float",
			"width": 160,
		},
		{"label": _("Content count"), "fieldname": "content_count", "fieldtype": "Int", "width": 120},
	]
	query = f"""
		SELECT s.name, s.source_name, AVG(c.importance), COUNT(c.name)
		FROM {TAB_RS} s
		LEFT JOIN {TAB_RC} c ON c.source = s.name
		GROUP BY s.name, s.source_name
		HAVING COUNT(c.name) > 0
		ORDER BY AVG(c.importance) DESC
	"""
	rows = frappe.db.sql(query, as_list=True)
	chart = None
	if rows:
		lim = rows[:14]
		chart = report_chart(
			[str(r[1]) for r in lim],
			[flt(r[2]) for r in lim],
			"bar",
			dataset_name=_("Avg"),
			fieldtype="Float",
		)
	return columns, rows, None, chart
