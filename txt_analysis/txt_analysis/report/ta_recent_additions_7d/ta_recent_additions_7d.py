# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

"""Parity: desktop ``report_recent_additions`` (7-day window, configurable)."""

import frappe
from frappe import _
from frappe.utils import cint

from txt_analysis.txt_analysis.report.report_common import TAB_CA, TAB_RC, TAB_RS, report_filters


def execute(filters: dict | None = None):
	f = report_filters(filters)
	days = max(1, min(cint(f.get("days") or 7), 365))
	columns = [
		{"label": _("Bucket"), "fieldname": "bucket", "fieldtype": "Data", "width": 160},
		{"label": _("Count"), "fieldname": "count", "fieldtype": "Int", "width": 100},
	]
	query = f"""
		SELECT 'Research Source' AS typ, COUNT(*) FROM {TAB_RS}
			WHERE creation >= DATE_SUB(NOW(), INTERVAL {days:d} DAY)
		UNION ALL
		SELECT 'Research Content', COUNT(*) FROM {TAB_RC}
			WHERE creation >= DATE_SUB(NOW(), INTERVAL {days:d} DAY)
		UNION ALL
		SELECT 'Content Analysis', COUNT(*) FROM {TAB_CA}
			WHERE creation >= DATE_SUB(NOW(), INTERVAL {days:d} DAY)
	"""
	return columns, frappe.db.sql(query, as_list=True)
