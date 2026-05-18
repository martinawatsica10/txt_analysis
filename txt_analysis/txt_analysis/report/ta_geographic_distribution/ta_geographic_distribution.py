# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import (
	TAB_RC,
	TAB_RS,
	SqlWhere,
	chart_from_sql_rows,
	report_filters,
)


def execute(filters: dict | None = None):
	f = report_filters(filters)
	columns = [
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 160},
		{"label": _("Sources"), "fieldname": "sources", "fieldtype": "Int", "width": 100},
		{"label": _("Contents"), "fieldname": "contents", "fieldtype": "Int", "width": 100},
		{
			"label": _("Avg Source Importance"),
			"fieldname": "avg_source_importance",
			"fieldtype": "Float",
			"width": 160,
		},
	]
	w = SqlWhere()
	w.like("s.country", f.get("country"))
	min_contents = max(0, cint(f.get("min_contents") or 0))
	query = f"""
		SELECT
			s.country,
			COUNT(DISTINCT s.name) AS sources,
			COUNT(c.name) AS contents,
			AVG(s.importance) AS avg_source_importance
		FROM {TAB_RS} s
		LEFT JOIN {TAB_RC} c ON c.source = s.name
		WHERE s.country IS NOT NULL AND s.country != ''
		AND {w.clause()}
		GROUP BY s.country
		HAVING COUNT(c.name) >= {min_contents:d}
		ORDER BY sources DESC
	"""
	rows = frappe.db.sql(query, tuple(w.values), as_list=True)
	chart = chart_from_sql_rows(
		rows,
		label_index=0,
		value_index=2,
		chart_type="bar",
		limit=14,
		dataset_name="Contents",
	)
	return columns, rows, None, chart
