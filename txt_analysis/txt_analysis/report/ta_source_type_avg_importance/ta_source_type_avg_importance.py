# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_importance_avg``."""

import frappe
from frappe import _
from frappe.utils import flt

from txt_analysis.txt_analysis.report.report_common import TAB_RS, report_chart


def execute(filters: dict | None = None):
	columns = [
		{"label": _("Source type"), "fieldname": "source_type", "fieldtype": "Data", "width": 180},
		{"label": _("Avg importance"), "fieldname": "avg_importance", "fieldtype": "Float", "width": 140},
	]
	query = f"""
		SELECT source_type, AVG(importance) AS avg_imp
		FROM {TAB_RS}
		WHERE source_type IS NOT NULL AND source_type != ''
		GROUP BY source_type
		ORDER BY avg_imp DESC
	"""
	rows = frappe.db.sql(query, as_list=True)
	chart = None
	if rows:
		lim = rows[:16]
		chart = report_chart(
			[str(r[0]) for r in lim],
			[flt(r[1]) for r in lim],
			"bar",
			dataset_name=_("Avg"),
			fieldtype="Float",
		)
	return columns, rows, None, chart
