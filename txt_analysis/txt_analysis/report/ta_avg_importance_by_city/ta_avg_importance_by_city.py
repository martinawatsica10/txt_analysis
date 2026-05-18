# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_avg_importance_city``."""

import frappe
from frappe import _
from frappe.utils import flt

from txt_analysis.txt_analysis.report.report_common import TAB_RS, report_chart


def execute(filters: dict | None = None):
	columns = [
		{"label": _("City"), "fieldname": "city", "fieldtype": "Data", "width": 140},
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 120},
		{"label": _("Avg importance"), "fieldname": "avg_importance", "fieldtype": "Float", "width": 130},
		{"label": _("Sources"), "fieldname": "source_count", "fieldtype": "Int", "width": 100},
	]
	query = f"""
		SELECT city, country, AVG(importance), COUNT(*)
		FROM {TAB_RS}
		WHERE city IS NOT NULL AND TRIM(city) != ''
		GROUP BY city, country
		ORDER BY AVG(importance) DESC
	"""
	rows = frappe.db.sql(query, as_list=True)
	chart = None
	if rows:
		lim = rows[:14]
		chart = report_chart(
			[f"{r[0]}, {r[1]}"[:40] for r in lim],
			[flt(r[2]) for r in lim],
			"bar",
			dataset_name=_("Avg"),
			fieldtype="Float",
		)
	return columns, rows, None, chart
