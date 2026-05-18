# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import (
	TAB_CA,
	SqlWhere,
	analyst_field_guide,
	chart_from_sql_rows,
	report_filters,
)


def execute(filters: dict | None = None):
	f = report_filters(filters)
	message = analyst_field_guide(
		"Classifications",
		[
			"Counts Content Analysis rows by classification string (not by research content).",
			"One content can appear under several classifications if it has multiple analysis rows.",
			"Filter by analysis date or partial classification text.",
		],
	)
	columns = [
		{"label": _("Classification"), "fieldname": "classification", "fieldtype": "Data", "width": 200},
		{"label": _("Count"), "fieldname": "count", "fieldtype": "Int", "width": 100},
	]
	w = SqlWhere()
	w.like("classification", f.get("classification"))
	w.date_gte("date_analysis", f.get("from_date"))
	w.date_lte("date_analysis", f.get("to_date"))
	query = f"""
		SELECT classification, COUNT(*) AS count
		FROM {TAB_CA}
		WHERE classification IS NOT NULL AND classification != ''
		AND {w.clause()}
		GROUP BY classification
		ORDER BY count DESC
	"""
	rows = frappe.db.sql(query, tuple(w.values), as_list=True)
	chart = chart_from_sql_rows(rows, chart_type="pie", limit=14, dataset_name=_("Rows"))
	return columns, rows, message, chart
