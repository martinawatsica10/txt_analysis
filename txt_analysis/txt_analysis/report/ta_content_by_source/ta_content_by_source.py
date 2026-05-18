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
		{
			"label": _("Source"),
			"fieldname": "source",
			"fieldtype": "Link",
			"options": "Research Source",
			"width": 180,
		},
		{"label": _("Source Name"), "fieldname": "source_name", "fieldtype": "Data", "width": 180},
		{"label": _("Source Type"), "fieldname": "source_type", "fieldtype": "Data", "width": 140},
		{"label": _("Content Count"), "fieldname": "content_count", "fieldtype": "Int", "width": 120},
	]
	w = SqlWhere()
	w.eq("s.name", f.get("source"))
	w.eq("s.source_type", f.get("source_type"))
	min_count = max(0, cint(f.get("min_content_count") or 1))
	query = f"""
		SELECT s.name, s.source_name, s.source_type, COUNT(c.name) AS content_count
		FROM {TAB_RS} s
		LEFT JOIN {TAB_RC} c ON c.source = s.name
		WHERE {w.clause()}
		GROUP BY s.name, s.source_name, s.source_type
		HAVING content_count >= {min_count:d}
		ORDER BY content_count DESC
	"""
	rows = frappe.db.sql(query, tuple(w.values), as_list=True)
	chart = chart_from_sql_rows(
		rows,
		label_index=1,
		value_index=3,
		chart_type="bar",
		limit=14,
		dataset_name="Contents",
	)
	return columns, rows, None, chart
