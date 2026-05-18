# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_source_statistics``."""

import frappe
from frappe import _
from frappe.utils import flt

from txt_analysis.txt_analysis.report.report_common import TAB_CA, TAB_RC, TAB_RS


def execute(filters: dict | None = None):
	columns = [
		{
			"label": _("Source"),
			"fieldname": "name",
			"fieldtype": "Link",
			"options": "Research Source",
			"width": 130,
		},
		{"label": _("Source name"), "fieldname": "source_name", "fieldtype": "Data", "width": 160},
		{"label": _("Type"), "fieldname": "source_type", "fieldtype": "Data", "width": 120},
		{"label": _("Importance"), "fieldname": "importance", "fieldtype": "Float", "width": 100},
		{"label": _("Country"), "fieldname": "country", "fieldtype": "Data", "width": 100},
		{"label": _("Content count"), "fieldname": "content_count", "fieldtype": "Int", "width": 110},
		{"label": _("Analysis rows"), "fieldname": "analysis_count", "fieldtype": "Int", "width": 110},
		{"label": _("Avg content importance"), "fieldname": "avg_c_imp", "fieldtype": "Float", "width": 150},
		{"label": _("Last content"), "fieldname": "last_content", "fieldtype": "Datetime", "width": 160},
	]
	query = f"""
		SELECT
			s.name,
			s.source_name,
			s.source_type,
			s.importance,
			s.country,
			COUNT(DISTINCT c.name),
			COUNT(a.name),
			AVG(c.importance),
			MAX(c.creation)
		FROM {TAB_RS} s
		LEFT JOIN {TAB_RC} c ON c.source = s.name
		LEFT JOIN {TAB_CA} a ON a.content = c.name
		GROUP BY s.name, s.source_name, s.source_type, s.importance, s.country
		ORDER BY s.importance DESC
	"""
	rows = frappe.db.sql(query, as_list=True)
	# normalize AVG where no contents → None to 0 for display
	out = []
	for r in rows:
		row = list(r)
		if row[6] is None:
			row[6] = flt(0)
		out.append(row)
	return columns, out
