# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_data_quality_metrics`` (Frappe field names)."""

import frappe
from frappe import _

from txt_analysis.txt_analysis.report.report_common import TAB_CA, TAB_RC, TAB_RS


def execute(filters: dict | None = None):
	columns = [
		{"label": _("Metric"), "fieldname": "metric", "fieldtype": "Data", "width": 260},
		{"label": _("Count"), "fieldname": "count", "fieldtype": "Int", "width": 100},
	]
	query = f"""
		SELECT 'Sources with description' AS metric, COUNT(*) FROM {TAB_RS}
			WHERE description IS NOT NULL AND TRIM(description) != ''
		UNION ALL
		SELECT 'Sources with city', COUNT(*) FROM {TAB_RS}
			WHERE city IS NOT NULL AND TRIM(city) != ''
		UNION ALL
		SELECT 'Contents with primary attachment', COUNT(*) FROM {TAB_RC}
			WHERE attachment IS NOT NULL AND attachment != ''
		UNION ALL
		SELECT 'Analysis with classification', COUNT(*) FROM {TAB_CA}
			WHERE classification IS NOT NULL AND TRIM(classification) != ''
	"""
	return columns, frappe.db.sql(query, as_list=True)
