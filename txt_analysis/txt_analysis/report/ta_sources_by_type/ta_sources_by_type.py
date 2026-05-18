# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import (
	TAB_RS,
	SqlWhere,
	chart_from_sql_rows,
	report_filters,
)


def execute(filters: dict | None = None):
	f = report_filters(filters)
	columns = [
		{"label": _("Source Type"), "fieldname": "source_type", "fieldtype": "Data", "width": 200},
		{"label": _("Count"), "fieldname": "count", "fieldtype": "Int", "width": 100},
	]
	w = SqlWhere()
	w.eq("country", f.get("country"))
	query = f"""
		SELECT source_type, COUNT(*) AS count
		FROM {TAB_RS}
		WHERE source_type IS NOT NULL AND source_type != ''
		AND {w.clause()}
		GROUP BY source_type
		ORDER BY count DESC
	"""
	rows = frappe.db.sql(query, tuple(w.values), as_list=True)
	chart = chart_from_sql_rows(rows, chart_type="donut", dataset_name=_("Sources"))
	total = sum(cint(r[1]) for r in rows) if rows else 0
	report_summary = [{"label": _("Sources (rows)"), "value": total, "datatype": "Int"}]
	return columns, rows, None, chart, report_summary
