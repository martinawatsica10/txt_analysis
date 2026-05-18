# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_avg_importance_country``."""

import frappe
from frappe import _
from frappe.utils import flt

from txt_analysis.txt_analysis.report.report_common import TAB_RS, report_chart


def execute(filters: dict | None = None):
	columns = [
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 140},
		{"label": _("Avg importance"), "fieldname": "avg_importance", "fieldtype": "Float", "width": 130},
		{"label": _("Sources"), "fieldname": "source_count", "fieldtype": "Int", "width": 100},
	]
	query = f"""
		SELECT country, AVG(importance), COUNT(*)
		FROM {TAB_RS}
		WHERE country IS NOT NULL AND country != ''
		GROUP BY country
		ORDER BY AVG(importance) DESC
	"""
	rows = frappe.db.sql(query, as_list=True)
	chart = None
	if rows:
		lim = rows[:14]
		chart = report_chart(
			[str(r[0]) for r in lim],
			[flt(r[1]) for r in lim],
			"bar",
			dataset_name=_("Avg"),
			fieldtype="Float",
		)
	return columns, rows, None, chart
