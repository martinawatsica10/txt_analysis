# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt

from __future__ import annotations

import frappe


def execute() -> None:
	"""Drop deprecated Legacy Audit Entry; Frappe's standard audit log replaces it."""
	if frappe.db.exists("Number Card", "TA Legacy Audit Count"):
		frappe.delete_doc("Number Card", "TA Legacy Audit Count", force=True)
	if frappe.db.exists("DocType", "Legacy Audit Entry"):
		frappe.delete_doc("DocType", "Legacy Audit Entry", force=True)
