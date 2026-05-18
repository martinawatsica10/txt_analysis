# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import cint, flt

from txt_analysis.txt_analysis.report.report_common import (
	TAB_CA,
	TAB_RC,
	SqlWhere,
	analyst_field_guide,
	report_chart,
	report_filters,
)


def execute(filters: dict | None = None):
	f = report_filters(filters)
	message = analyst_field_guide(
		"Coverage",
		[
			"Analyzed means at least one Content Analysis row points at the research content.",
			"Coverage % = analyzed contents ÷ all contents in the filtered set.",
			"Optional source filter limits the universe to one research source.",
		],
	)
	columns = [
		{"label": _("Total Contents"), "fieldname": "total_contents", "fieldtype": "Int", "width": 140},
		{"label": _("Analyzed Contents"), "fieldname": "analyzed_contents", "fieldtype": "Int", "width": 160},
		{"label": _("Coverage %"), "fieldname": "coverage_percent", "fieldtype": "Float", "width": 120},
	]
	w = SqlWhere()
	w.eq("c.source", f.get("source"))
	query = f"""
		SELECT
			COUNT(DISTINCT c.name) AS total_contents,
			COUNT(DISTINCT CASE WHEN a.name IS NOT NULL THEN c.name END) AS analyzed_contents,
			CASE
				WHEN COUNT(DISTINCT c.name) = 0 THEN 0.0
				ELSE ROUND(
					COUNT(DISTINCT CASE WHEN a.name IS NOT NULL THEN c.name END) * 100.0
					/ NULLIF(COUNT(DISTINCT c.name), 0),
					2
				)
			END AS coverage_percent
		FROM {TAB_RC} c
		LEFT JOIN {TAB_CA} a ON a.content = c.name
		WHERE {w.clause()}
	"""
	rows = frappe.db.sql(query, tuple(w.values), as_list=True)
	chart = None
	report_summary = []
	if rows and rows[0]:
		total, analyzed, pct = rows[0]
		total, analyzed = cint(total), cint(analyzed)
		pct = flt(pct)
		chart = report_chart(
			[_("Analyzed"), _("Not analyzed")],
			[analyzed, max(total - analyzed, 0)],
			"donut",
			dataset_name="Contents",
		)
		report_summary = [
			{"label": _("Coverage %"), "value": pct, "datatype": "Float"},
			{"label": _("Total contents"), "value": total, "datatype": "Int"},
			{"label": _("Analyzed"), "value": analyzed, "datatype": "Int"},
		]
	return columns, rows, message, chart, report_summary
