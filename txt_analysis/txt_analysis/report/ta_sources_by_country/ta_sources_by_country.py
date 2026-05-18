# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import (
	TAB_RS,
	SqlWhere,
	chart_from_sql_rows,
	report_filters,
)


def execute(filters: dict | None = None):
	f = report_filters(filters)
	columns = [
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 160},
		{"label": _("Count"), "fieldname": "count", "fieldtype": "Int", "width": 100},
	]
	w = SqlWhere()
	w.eq("source_type", f.get("source_type"))
	query = f"""
		SELECT country, COUNT(*) AS count
		FROM {TAB_RS}
		WHERE country IS NOT NULL AND country != ''
		AND {w.clause()}
		GROUP BY country
		ORDER BY count DESC
	"""
	rows = frappe.db.sql(query, tuple(w.values), as_list=True)
	chart = chart_from_sql_rows(rows, chart_type="bar", limit=18, dataset_name=_("Sources"))
	return columns, rows, None, chart
