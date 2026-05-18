# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_importance_distribution`` (sources)."""

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import TAB_RS, chart_from_sql_rows


def execute(filters: dict | None = None):
	columns = [
		{"label": _("Band"), "fieldname": "band", "fieldtype": "Data", "width": 120},
		{"label": _("Count"), "fieldname": "count", "fieldtype": "Int", "width": 100},
	]
	query = f"""
		SELECT band, COUNT(*) AS cnt
		FROM (
			SELECT
				CASE
					WHEN importance >= 0.8 THEN 'Very High'
					WHEN importance >= 0.6 THEN 'High'
					WHEN importance >= 0.4 THEN 'Medium'
					WHEN importance >= 0.2 THEN 'Low'
					ELSE 'Very Low'
				END AS band
			FROM {TAB_RS}
		) bands
		GROUP BY band
		ORDER BY cnt DESC
	"""
	rows = frappe.db.sql(query, as_list=True)
	chart = chart_from_sql_rows(rows, chart_type="donut", dataset_name=_("Sources"))
	return columns, rows, None, chart
