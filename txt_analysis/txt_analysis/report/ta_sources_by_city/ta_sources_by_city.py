# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_sources_by_city``."""

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import TAB_RS, chart_from_sql_rows


def execute(filters: dict | None = None):
	columns = [
		{"label": _("City"), "fieldname": "city", "fieldtype": "Data", "width": 140},
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 120},
		{"label": _("Count"), "fieldname": "count", "fieldtype": "Int", "width": 100},
	]
	query = f"""
		SELECT city, country, COUNT(*) AS cnt
		FROM {TAB_RS}
		WHERE city IS NOT NULL AND TRIM(city) != ''
		GROUP BY city, country
		ORDER BY cnt DESC
	"""
	rows = frappe.db.sql(query, as_list=True)
	chart = chart_from_sql_rows(
		rows,
		label_index=0,
		value_index=2,
		chart_type="bar",
		limit=14,
		dataset_name=_("Sources"),
	)
	return columns, rows, None, chart
