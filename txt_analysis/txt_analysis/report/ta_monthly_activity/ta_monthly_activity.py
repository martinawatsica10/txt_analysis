# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop monthly strftime templates (contents / sources / analysis)."""

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import (
	TAB_CA,
	TAB_RC,
	TAB_RS,
	chart_from_sql_rows,
	report_filters,
)


def execute(filters: dict | None = None):
	f = report_filters(filters)
	doc = (f.get("document") or "Research Content").strip()
	columns = [
		{"label": _("Month"), "fieldname": "month", "fieldtype": "Data", "width": 100},
		{"label": _("Count"), "fieldname": "count", "fieldtype": "Int", "width": 100},
	]
	if doc == "Research Source":
		query = f"""
			SELECT DATE_FORMAT(creation, '%Y-%m') AS ym, COUNT(*) AS cnt
			FROM {TAB_RS}
			GROUP BY ym
			ORDER BY ym DESC
		"""
	elif doc == "Content Analysis":
		query = f"""
			SELECT DATE_FORMAT(COALESCE(date_analysis, creation), '%Y-%m') AS ym, COUNT(*) AS cnt
			FROM {TAB_CA}
			GROUP BY ym
			ORDER BY ym DESC
		"""
	else:
		query = f"""
			SELECT DATE_FORMAT(creation, '%Y-%m') AS ym, COUNT(*) AS cnt
			FROM {TAB_RC}
			GROUP BY ym
			ORDER BY ym DESC
		"""
	rows = frappe.db.sql(query, as_list=True)
	chart = (
		chart_from_sql_rows(
			list(reversed(rows[-18:])),
			chart_type="bar",
			dataset_name=_("Count"),
		)
		if rows
		else None
	)
	return columns, rows, None, chart
