# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import (
	TAB_RC,
	SqlWhere,
	analyst_field_guide,
	chart_from_sql_rows,
	report_filters,
)


def execute(filters: dict | None = None):
	f = report_filters(filters)
	message = analyst_field_guide(
		"Pipeline status",
		[
			"Counts research contents by Pipeline status (Capture → Published).",
			"Leave status empty for all buckets; pick one to chart a single slice vs the rest in the table.",
			"Pair with the Content pipeline Kanban on the workspace for operational triage.",
		],
	)
	columns = [
		{"label": _("Pipeline status"), "fieldname": "content_status", "fieldtype": "Data", "width": 160},
		{"label": _("Count"), "fieldname": "count", "fieldtype": "Int", "width": 100},
	]
	if not frappe.db.has_column("Research Content", "content_status"):
		return columns, [], message, None, None

	w = SqlWhere()
	w.eq("content_status", f.get("content_status"))
	query = f"""
		SELECT content_status, COUNT(*) AS cnt
		FROM {TAB_RC}
		WHERE {w.clause()}
		GROUP BY content_status
		ORDER BY cnt DESC
	"""
	rows = frappe.db.sql(query, tuple(w.values), as_list=True)
	chart = chart_from_sql_rows(rows, chart_type="pie", dataset_name=_("Contents"))
	total = sum(cint(r[1]) for r in rows) if rows else 0
	report_summary = [{"label": _("Total contents"), "value": total, "datatype": "Int"}]
	return columns, rows, message, chart, report_summary
