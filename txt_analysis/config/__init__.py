# Copyright (c) 2026, Txt Analysis and contributors
# For license information, please see license.txt


def has_app_permission() -> bool:
	"""Expose Txt Analysis in the app selector for authenticated desk sessions."""
	import frappe

	return bool(frappe.session.user and frappe.session.user != "Guest")
