# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import TAB_CA, TAB_RC, TAB_RS, SqlWhere, report_filters


def execute(filters: dict | None = None):
	f = report_filters(filters)
	columns = [
		{
			"label": _("Content"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Content",
			"width": 160,
		},
		{"label": _("Title"), "fieldname": "title", "fieldtype": "Data", "width": 200},
		{
			"label": _("Source"),
			"fieldname": "source",
			"fieldtype": "Link",
			"options": "Research Source",
			"width": 160,
		},
		{"label": _("Source Name"), "fieldname": "source_name", "fieldtype": "Data", "width": 180},
		{"label": _("Pipeline status"), "fieldname": "content_status", "fieldtype": "Data", "width": 130},
		{"label": _("Created"), "fieldname": "creation", "fieldtype": "Datetime", "width": 160},
	]
	w = SqlWhere()
	w.eq("c.source", f.get("source"))
	w.eq("c.content_status", f.get("content_status"))
	w.date_gte("c.creation", f.get("from_date"))
	w.date_lte("c.creation", f.get("to_date"))
	w.like("c.title", f.get("title"))
	query = f"""
		SELECT c.name, c.title, c.source, s.source_name, c.content_status, c.creation
		FROM {TAB_RC} c
		LEFT JOIN {TAB_RS} s ON s.name = c.source
		LEFT JOIN {TAB_CA} a ON a.content = c.name
		WHERE a.name IS NULL AND {w.clause()}
		ORDER BY c.creation DESC
	"""
	return columns, frappe.db.sql(query, tuple(w.values), as_list=True)
