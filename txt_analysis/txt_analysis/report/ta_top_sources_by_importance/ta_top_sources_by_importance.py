# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import cint, flt

from txt_analysis.txt_analysis.report.report_common import TAB_RS, SqlWhere, report_chart, report_filters


def execute(filters: dict | None = None):
	f = report_filters(filters)
	columns = [
		{
			"label": _("Source Doc"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Source",
			"width": 140,
		},
		{"label": _("Source Name"), "fieldname": "source_name", "fieldtype": "Data", "width": 180},
		{"label": _("Type"), "fieldname": "source_type", "fieldtype": "Data", "width": 140},
		{"label": _("Importance"), "fieldname": "importance", "fieldtype": "Float", "width": 110},
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 120},
		{"label": _("City"), "fieldname": "city", "fieldtype": "Data", "width": 120},
	]
	w = SqlWhere()
	w.eq("country", f.get("country"))
	w.eq("source_type", f.get("source_type"))
	w.gte_number("importance", f.get("min_importance"))
	limit_rows = max(1, min(cint(f.get("limit_rows") or 40), 500))
	query = f"""
		SELECT name, source_name, source_type, importance, country, city
		FROM {TAB_RS}
		WHERE {w.clause()}
		ORDER BY importance DESC
		LIMIT {limit_rows:d}
	"""
	rows = frappe.db.sql(query, tuple(w.values), as_list=True)
	lim = rows[:15]
	labels = [str(r[1]) for r in lim]
	values = [flt(r[3]) for r in lim]
	chart = (
		report_chart(labels, values, "bar", dataset_name="Importance", fieldtype="Float") if rows else None
	)
	return columns, rows, None, chart
