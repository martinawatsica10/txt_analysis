# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import (
	TAB_CA,
	TAB_RC,
	TAB_RS,
	SqlWhere,
	analyst_field_guide,
	report_filters,
)


def execute(filters: dict | None = None):
	f = report_filters(filters)
	message = analyst_field_guide(
		"Full library join",
		[
			"One row per source–content–analysis combination; sources repeat when they have many items.",
			"Use filters below to narrow by source, pipeline status, dates, title, or classification.",
			"Doc columns open the live record; preview is trimmed plain text from the editor.",
		],
	)
	columns = get_columns()
	w = SqlWhere()
	w.eq("s.name", f.get("source"))
	w.eq("c.content_status", f.get("content_status"))
	w.date_gte("c.creation", f.get("from_date"))
	w.date_lte("c.creation", f.get("to_date"))
	w.like("c.title", f.get("title"))
	w.like("a.classification", f.get("classification"))
	query = f"""
		SELECT
			s.name AS source_doc,
			s.source_name,
			s.source_type,
			s.country,
			s.city,
			s.importance AS source_importance,
			c.name AS content_doc,
			c.title,
			c.importance AS content_importance,
			LEFT(c.content_data, 240) AS content_preview,
			a.name AS analysis_doc,
			a.classification,
			a.date_analysis
		FROM {TAB_RS} s
		LEFT JOIN {TAB_RC} c ON c.source = s.name
		LEFT JOIN {TAB_CA} a ON a.content = c.name
		WHERE {w.clause()}
		ORDER BY s.modified DESC, c.creation DESC
	"""
	data = frappe.db.sql(query, tuple(w.values), as_list=True)
	report_summary = [{"label": _("Rows"), "value": len(data), "datatype": "Int"}]
	return columns, data, message, None, report_summary


def get_columns():
	return [
		{
			"label": _("Source Doc"),
			"fieldname": "source_doc",
			"fieldtype": "Link",
			"options": "Research Source",
			"width": 130,
		},
		{"label": _("Source Name"), "fieldname": "source_name", "fieldtype": "Data", "width": 160},
		{"label": _("Type"), "fieldname": "source_type", "fieldtype": "Data", "width": 120},
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 100},
		{"label": _("City"), "fieldname": "city", "fieldtype": "Data", "width": 100},
		{"label": _("Src Importance"), "fieldname": "source_importance", "fieldtype": "Float", "width": 110},
		{
			"label": _("Content Doc"),
			"fieldname": "content_doc",
			"fieldtype": "Link",
			"options": "Research Content",
			"width": 130,
		},
		{"label": _("Title"), "fieldname": "title", "fieldtype": "Data", "width": 180},
		{"label": _("Cnt Importance"), "fieldname": "content_importance", "fieldtype": "Float", "width": 110},
		{"label": _("Content Preview"), "fieldname": "content_preview", "fieldtype": "Text", "width": 250},
		{
			"label": _("Analysis Doc"),
			"fieldname": "analysis_doc",
			"fieldtype": "Link",
			"options": "Content Analysis",
			"width": 130,
		},
		{"label": _("Classification"), "fieldname": "classification", "fieldtype": "Data", "width": 140},
		{"label": _("Analysis Date"), "fieldname": "date_analysis", "fieldtype": "Datetime", "width": 160},
	]
