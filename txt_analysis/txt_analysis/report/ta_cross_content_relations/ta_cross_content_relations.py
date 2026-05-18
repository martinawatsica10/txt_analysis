# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import (
	TAB_RC,
	TAB_RCR,
	SqlWhere,
	analyst_field_guide,
	report_filters,
)


def execute(filters: dict | None = None):
	f = report_filters(filters)
	message = analyst_field_guide(
		"How to use this report",
		[
			"Each row is one cross-reference you defined between two research contents.",
			"Use filters to narrow by relation type or title text on either side.",
			"Pair this list with the interactive Research relationship map on the workspace.",
		],
	)
	columns = [
		{
			"label": _("From (doc)"),
			"fieldname": "from_doc",
			"fieldtype": "Link",
			"options": "Research Content",
			"width": 140,
		},
		{"label": _("From title"), "fieldname": "from_title", "fieldtype": "Data", "width": 200},
		{"label": _("Relation"), "fieldname": "relation_type", "fieldtype": "Data", "width": 160},
		{
			"label": _("To (doc)"),
			"fieldname": "to_doc",
			"fieldtype": "Link",
			"options": "Research Content",
			"width": 140,
		},
		{"label": _("To title"), "fieldname": "to_title", "fieldtype": "Data", "width": 200},
		{"label": _("Strength"), "fieldname": "strength", "fieldtype": "Float", "width": 90},
	]
	if not frappe.db.has_table("tabResearch Content Relation"):
		return columns, [], message, None, None

	w = SqlWhere()
	w.eq("r.relation_type", f.get("relation_type"))
	w.like("p.title", f.get("from_title"))
	w.like("c.title", f.get("to_title"))
	query = f"""
		SELECT
			p.name,
			p.title,
			r.relation_type,
			r.related_content,
			c.title,
			r.strength
		FROM {TAB_RCR} r
		INNER JOIN {TAB_RC} p ON p.name = r.parent
		INNER JOIN {TAB_RC} c ON c.name = r.related_content
		WHERE {w.clause()}
		ORDER BY p.modified DESC, r.idx ASC
	"""
	data = frappe.db.sql(query, tuple(w.values), as_list=True)
	report_summary = [{"label": _("Cross-links"), "value": len(data), "datatype": "Int"}]
	return columns, data, message, None, report_summary
