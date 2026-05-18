# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import TAB_CA, TAB_RC, TAB_RS, analyst_field_guide


def execute(filters: dict | None = None):
	message = analyst_field_guide(
		"Metric definitions",
		[
			"Totals are row counts in each primary table (sources, contents, analysis rows).",
			"Averages use numeric importance fields; nulls are ignored by SQL.",
			"Sources with content / contents with analysis measure link coverage (not uniqueness of joins).",
		],
	)
	columns = [
		{"label": _("Metric"), "fieldname": "metric", "fieldtype": "Data", "width": 220},
		{"label": _("Value"), "fieldname": "value", "fieldtype": "Data", "width": 160},
	]
	query = f"""
		SELECT 'Total Sources' AS metric, CAST(COUNT(*) AS CHAR) FROM {TAB_RS}
		UNION ALL SELECT 'Total Contents', CAST(COUNT(*) AS CHAR) FROM {TAB_RC}
		UNION ALL SELECT 'Total Analysis Rows', CAST(COUNT(*) AS CHAR) FROM {TAB_CA}
		UNION ALL SELECT 'Avg Source Importance', CAST(ROUND(AVG(importance), 4) AS CHAR) FROM {TAB_RS}
		UNION ALL SELECT 'Avg Content Importance', CAST(ROUND(AVG(importance), 4) AS CHAR) FROM {TAB_RC}
		UNION ALL SELECT 'Sources With Content', CAST(COUNT(DISTINCT source) AS CHAR) FROM {TAB_RC} WHERE source IS NOT NULL AND source != ''
		UNION ALL SELECT 'Contents With Analysis', CAST(COUNT(DISTINCT content) AS CHAR) FROM {TAB_CA} WHERE content IS NOT NULL AND content != ''
	"""
	data_raw = frappe.db.sql(query, as_list=True)
	metrics = {row[0]: row[1] for row in data_raw}
	data = [[_(row[0]), row[1]] for row in data_raw]
	report_summary = [
		{"label": _("Sources"), "value": cint(metrics.get("Total Sources")), "datatype": "Int"},
		{"label": _("Contents"), "value": cint(metrics.get("Total Contents")), "datatype": "Int"},
		{"label": _("Analysis rows"), "value": cint(metrics.get("Total Analysis Rows")), "datatype": "Int"},
		{
			"label": _("Contents w/ analysis"),
			"value": cint(metrics.get("Contents With Analysis")),
			"datatype": "Int",
		},
	]
	return columns, data, message, None, report_summary
