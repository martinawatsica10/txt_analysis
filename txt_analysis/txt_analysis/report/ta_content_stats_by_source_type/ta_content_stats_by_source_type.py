# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_content_stats_by_type``."""

import frappe
from frappe import _
from frappe.utils import flt

from txt_analysis.txt_analysis.report.report_common import TAB_CA, TAB_RC, TAB_RS


def execute(filters: dict | None = None):
	columns = [
		{"label": _("Source type"), "fieldname": "source_type", "fieldtype": "Data", "width": 160},
		{"label": _("Distinct sources"), "fieldname": "source_count", "fieldtype": "Int", "width": 130},
		{"label": _("Content rows"), "fieldname": "content_count", "fieldtype": "Int", "width": 120},
		{"label": _("Avg content importance"), "fieldname": "avg_c_imp", "fieldtype": "Float", "width": 160},
		{"label": _("Analysis rows"), "fieldname": "analysis_count", "fieldtype": "Int", "width": 120},
	]
	query = f"""
		SELECT
			s.source_type,
			COUNT(DISTINCT s.name),
			COUNT(c.name),
			AVG(c.importance),
			COUNT(a.name)
		FROM {TAB_RS} s
		LEFT JOIN {TAB_RC} c ON c.source = s.name
		LEFT JOIN {TAB_CA} a ON a.content = c.name
		WHERE s.source_type IS NOT NULL AND s.source_type != ''
		GROUP BY s.source_type
		ORDER BY COUNT(c.name) DESC
	"""
	rows = frappe.db.sql(query, as_list=True)
	out = []
	for r in rows:
		row = list(r)
		if row[3] is None:
			row[3] = flt(0)
		out.append(row)
	return columns, out
